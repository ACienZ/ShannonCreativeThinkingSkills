import { join } from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import { inspect, layout, readText, RECORD, rootFor } from './layout.mjs';
import { digest, files, stage } from './payload.mjs';
import { insert, revise } from './instructions.mjs';
import { commit, parents, snapshot } from './transaction.mjs';
import { preview } from './preview.mjs';

function conflict(reason) {
  throw new Error(`冲突  ${reason}。已停止，请先备份并核对手动修改。`);
}

function readRecord(root, scope) {
  const data = readText(root, RECORD);
  if (data === null) return null;
  let record;
  try { record = JSON.parse(data); } catch { conflict(`${RECORD} 格式错误`); }
  const saved = record?.options;
  const validHash = hash => typeof hash === 'string' && /^[a-f0-9]{64}$/.test(hash);
  if (record?.format !== 1 || Object.keys(record).length !== 7 ||
      typeof record.version !== 'string' || !/^\d+\.\d+\.\d+([-+][\w.+-]+)?$/.test(record.version) ||
      !['both', 'codex', 'claude'].includes(saved?.client) || saved.scope !== scope ||
      Object.keys(saved).length !== 4 || typeof saved.hint !== 'boolean' ||
      !(saved.mode === 'copy' || (saved.mode === 'symlink' && saved.client === 'both')) ||
      !Array.isArray(record.skills) || !Array.isArray(record.createdDirs) ||
      !Array.isArray(record.instructions) || record.instructions.some(entry =>
        typeof entry?.path !== 'string' || Object.keys(entry).length !== 4 || !validHash(entry.hash)) ||
      files.some(file => !validHash(record.files?.[file])) ||
      !isDeepStrictEqual(Object.keys(record.files ?? {}).sort(), [...files].sort())) {
    conflict(`${RECORD} 未知或不完整`);
  }
  return record;
}

function fileData(data, previous, mode = 0o644) {
  return data === null ? null : { data: Buffer.from(data), mode: previous?.mode ?? mode };
}

// 所有目标都从允许的客户端路径重新计算。不可用记录里提供的任意路径删除文件。
export function prepare(request, bundle, context = {}) {
  const { action, options } = request;
  const root = rootFor(options.scope, context);
  const old = readRecord(root, options.scope);
  if (!old && action !== 'install') throw new Error(`没有找到此范围的安装记录  ${root}`);
  if (old && action === 'install' && !isDeepStrictEqual(old.options, options)) {
    conflict('已有安装的选项不同。保留原选项可用 update，需要换选项请先 uninstall');
  }
  const remove = action === 'uninstall';
  const paths = old?.instructions.map(entry => entry.path);
  const target = layout(old?.options ?? options, context, remove ? paths : undefined);
  const { skills, instructions } = target;
  if (old && (!isDeepStrictEqual(skills, old.skills) ||
      !isDeepStrictEqual(instructions, paths))) {
    conflict('客户端路径或生效的指令文件与安装记录不一致。请核对原安装位置和客户端配置');
  }
  const view = preview(target, old, action, bundle.trigger);
  if (view.conflicts.length) conflict(view.conflicts.join('\n'));

  const changes = [];
  const destinations = [RECORD];
  function change(path, before, after) {
    destinations.push(path);
    if (!isDeepStrictEqual(before, after)) changes.push({ path, before, after });
  }
  const hashes = Object.fromEntries(files.map(path => [path, digest(bundle.files[path])]));
  for (const skill of skills) {
    if (skill.link) {
      const before = snapshot(root, skill.path);
      if (old && before?.link !== skill.link) conflict(`软链接已经改变  ${skill.path}`);
      change(skill.path, before, remove ? null : { link: skill.link });
      continue;
    }
    for (const file of files) {
      const path = join(skill.path, file);
      const before = snapshot(root, path);
      if (old && (!before?.data || digest(before.data) !== old.files[file])) {
        conflict(`受管文件丢失或已手改  ${path}`);
      }
      if (!old && before) conflict(`目标已存在  ${path}`);
      change(path, before, remove ? null : fileData(bundle.files[file], before));
    }
  }

  const entries = [];
  for (const [i, path] of instructions.entries()) {
    const before = snapshot(root, path);
    const input = readText(root, path);
    const { output, entry } = old
      ? revise(old.instructions[i], input, remove ? null : bundle.trigger)
      : insert(path, input, bundle.trigger);
    change(path, before, fileData(output, before));
    if (entry) entries.push(entry);
  }

  const allowed = parents(destinations);
  const createdDirs = old?.createdDirs ?? allowed.filter(dir => inspect(root, dir) === 'missing');
  if (createdDirs.some(dir => !allowed.includes(dir))) conflict('记录中含有不受管的目录');
  const record = {
    format: 1, version: bundle.version, options: target.options,
    skills, files: hashes, instructions: entries, createdDirs,
  };
  const before = snapshot(root, RECORD);
  const output = remove ? null : JSON.stringify(record, null, 2) + '\n';
  change(RECORD, before, fileData(output, before, 0o600));
  if (old && !remove && changes.length) {
    view.lines.push('将要写入', ...changes.map(change => '  ' + change.path));
  }
  return { root, request, target, view, changes, cleanup: remove ? createdDirs : [] };
}

export async function apply(plan, bundle, context = {}) {
  if (!plan.changes.length) return [];
  const payload = plan.request.action === 'uninstall' ? bundle : await stage(bundle, context.install);
  // 准备依赖和等待确认期间可能有人编辑过文件。只执行用户刚刚看到的计划。
  const current = prepare(plan.request, payload, context);
  if (!isDeepStrictEqual(plan, current)) throw new Error('预览后目标已变化，请重新预览。');
  return commit(current, context.afterWrite);
}
