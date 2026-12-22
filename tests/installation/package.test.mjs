import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { NAME, trigger, version } from '../../installer/layout.mjs';

const root = new URL('../../', import.meta.url);
const read = path => readFileSync(new URL(path, root), 'utf8');

test('npm exposes one executable and only the selected installer and Skill files', () => {
  const manifest = JSON.parse(read('package.json'));
  assert.equal(manifest.dependencies.skills, '1.12.1');
  assert.deepEqual(manifest.bin, { 'shannon-thinking': 'installer/cli.mjs' });
  const npm = process.env.npm_execpath;
  const [packed] = JSON.parse(execFileSync(
    npm ? process.execPath : 'npm',
    [...(npm ? [npm] : []), 'pack', '--dry-run', '--ignore-scripts', '--json'],
    { cwd: fileURLToPath(root), encoding: 'utf8' },
  ));
  assert.equal(packed.version, version);
  assert.deepEqual(packed.files.map(file => file.path).sort(), [
    'README.md', 'README.zh-CN.md', 'package.json',
    'installer/cli.mjs', 'installer/options.mjs',
    'installer/preview.mjs', 'installer/layout.mjs', 'installer/trigger.md',
    'installer/payload.mjs', 'installer/lifecycle.mjs', 'installer/instructions.mjs',
    'installer/transaction.mjs',
    'skills/shannon-thinking/SKILL.md',
    'skills/shannon-thinking/references/cases.md',
    'skills/shannon-thinking/references/methods.md',
    'skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf',
  ].sort());
});

test('the optional instruction names the bundled skill', () => {
  const metadata = read(`skills/${NAME}/SKILL.md`).split('---')[1];
  assert.ok(metadata.split(/\r?\n/).includes(`name: ${NAME}`));
  assert.ok(trigger.includes('`' + NAME + '`'));
});
