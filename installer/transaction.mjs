import { chmodSync, lstatSync, mkdirSync, readFileSync, readlinkSync, renameSync,
         rmdirSync, symlinkSync, unlinkSync, writeFileSync } from 'node:fs';
import { randomUUID } from 'node:crypto';
import { dirname, join } from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import { inspect, RECORD } from './layout.mjs';

export function snapshot(root, path) {
  const target = join(root, path);
  const kind = inspect(root, path);
  if (kind === 'missing') return null;
  if (kind === 'link') return { link: readlinkSync(target) };
  if (kind !== 'file') throw new Error(`目标不是普通文件  ${path}`);
  const stat = lstatSync(target);
  if (stat.nlink !== 1) throw new Error(`文件存在其他硬链接，已停止  ${path}`);
  return { data: readFileSync(target), mode: stat.mode & 0o777 };
}

export function parents(paths) {
  const dirs = new Set();
  for (const file of paths) {
    for (let p = dirname(file); p !== '.'; p = dirname(p)) dirs.add(p);
  }
  return [...dirs].sort((a, b) => a.length - b.length);
}

function replace(root, { path, before, after }) {
  const target = join(root, path);
  const check = () => {
    if (!isDeepStrictEqual(snapshot(root, path), before)) {
      throw new Error(`文件在预览后已变化  ${path}`);
    }
  };
  check();
  if (!after) return unlinkSync(target);
  if (after.link) {
    if (before) throw new Error(`拒绝覆盖现有链接  ${path}`);
    try {
      return symlinkSync(after.link, target, 'dir');
    } catch (error) {
      throw new Error(`软链接创建失败，可选 --mode copy 重试。${error.message}`);
    }
  }

  // 同一目录暂存，再改名。写到一半的内容不会取代原件。
  const temp = join(dirname(target), '.shannon-' + randomUUID());
  try {
    writeFileSync(temp, after.data, { flag: 'wx', mode: 0o600 });
    chmodSync(temp, after.mode);
    check();
    renameSync(temp, target);
  } finally {
    if (lstatSync(temp, { throwIfNoEntry: false })) unlinkSync(temp);
  }
}

function removeEmpty(root, dirs, warnings) {
  for (const path of [...dirs].reverse()) {
    try {
      if (inspect(root, path) === 'directory') rmdirSync(join(root, path));
    } catch (error) {
      // 用户在目录里加过自己的文件时，目录与新增内容一起保留。
      if (!['ENOTEMPTY', 'EEXIST'].includes(error.code)) warnings.push(error.message);
    }
  }
}

export function commit(plan, afterWrite = () => {}) {
  const { root, changes, cleanup } = plan;
  const created = [];
  const written = [];
  const warnings = [];
  const lock = join(root, dirname(RECORD), 'install.lock');
  let locked = false;
  let failure;
  try {
    for (const dir of parents([RECORD, ...changes.filter(op => op.after).map(op => op.path)])) {
      if (inspect(root, dir) === 'missing') {
        mkdirSync(join(root, dir));
        created.push(dir);
      } else if (inspect(root, dir) !== 'directory') {
        throw new Error(`不允许写入链接目录  ${dir}`);
      }
    }
    mkdirSync(lock);
    locked = true;
    for (const change of changes) {
      replace(root, change);
      written.push(change);
      afterWrite(change.path);
    }
  } catch (error) {
    failure = error;
    for (const { path, before, after } of written.reverse()) {
      try {
        replace(root, { path, before: after, after: before });
      } catch (rollback) {
        warnings.push(`请手动核对 ${path}。${rollback.message}`);
      }
    }
  } finally {
    if (locked) {
      try { rmdirSync(lock); } catch (error) { warnings.push(error.message); }
    }
  }
  removeEmpty(root, failure ? created : cleanup, warnings);
  if (failure) {
    const status = warnings.length ? warnings.join('\n') : '本次已写入的内容已回退。';
    throw new Error(`${failure.message}\n${status}`);
  }
  return warnings;
}
