import { createHash } from 'node:crypto';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { inspect, NAME, trigger, version } from './layout.mjs';

const source = fileURLToPath(new URL('../skills/shannon-thinking/', import.meta.url));
export const files = [
  'SKILL.md', 'references/methods.md', 'references/cases.md',
  'references/claude-shannon-creative-thinking-1952.pdf',
];
export const digest = bytes => createHash('sha256').update(bytes).digest('hex');

function contents(folder) {
  return Object.fromEntries(files.map(file => {
    if (inspect(folder, file) !== 'file') throw new Error(`Skill 资料缺失或不是普通文件  ${file}`);
    return [file, readFileSync(join(folder, file))];
  }));
}

export function bundled() {
  return { version, trigger, files: contents(source) };
}

// Skills CLI 只接触隔离的中转目录，不让它覆盖客户端里的同名内容。
export async function stage(bundle, install) {
  const installSkills = install ?? (await import('skills')).installSkills;
  const cwd = mkdtempSync(join(tmpdir(), 'shannon-stage-'));
  try {
    const result = await installSkills(source, {
      cwd, scope: 'project', agents: ['universal'], skills: [NAME], mode: 'copy',
      lockfile: false, telemetry: false, gitignore: false, duplicates: 'error', symlinks: 'reject',
    });
    if (result.failed.length || result.installed.length !== 1) {
      throw new Error(result.failed[0]?.message ?? 'Skills CLI 没有准备好唯一的 Skill。');
    }
    const staged = contents(join(cwd, '.agents', 'skills', NAME));
    for (const file of files) {
      if (!staged[file].equals(bundle.files[file])) throw new Error(`中转文件校验失败  ${file}`);
    }
    return { ...bundle, files: staged };
  } finally {
    rmSync(cwd, { recursive: true, force: true });
  }
}
