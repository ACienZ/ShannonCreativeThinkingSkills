import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, realpathSync,
         rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { layout, NAME, RECORD, START } from '../../installer/layout.mjs';
import { parse, select } from '../../installer/options.mjs';
import { preview } from '../../installer/preview.mjs';

const repo = fileURLToPath(new URL('../../', import.meta.url));
const bin = join(repo, 'installer', 'cli.mjs');
const defaults = { scope: 'project', client: 'both', mode: 'symlink', hint: true };
const codex = join('.agents', 'skills', NAME);
const claude = join('.claude', 'skills', NAME);

function fixture(t) {
  const home = realpathSync(mkdtempSync(join(tmpdir(), 'shannon-preview-')));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const cwd = join(home, 'parent', 'project');
  mkdirSync(cwd, { recursive: true });
  function write(file, text = 'existing\n') {
    mkdirSync(dirname(join(cwd, file)), { recursive: true });
    writeFileSync(join(cwd, file), text);
  }
  const env = { HOME: home, PATH: process.env.PATH };
  const plan = (overrides = {}) => layout({ ...defaults, ...overrides }, { home, cwd, env });
  const cli = (...args) => spawnSync(process.execPath, [bin, ...args], { cwd, env, encoding: 'utf8' });
  return { home, cwd, env, write, plan, cli };
}

test('default project plan shares a persistent copy and one prompt', t => {
  const { cwd, plan } = fixture(t);
  const result = plan();
  assert.equal(result.root, cwd);
  assert.equal(result.skills[0].path, codex);
  const link = result.skills[1];
  assert.equal(link.path, claude);
  assert.equal(resolve(cwd, dirname(link.path), link.link), join(cwd, codex));
  assert.deepEqual(result.instructions, ['AGENTS.md']);
  assert.deepEqual(plan({ mode: 'copy' }).skills, [{ path: codex }, { path: claude }]);
  assert.deepEqual(plan({ client: 'claude' }).skills, [{ path: claude }]);
  assert.deepEqual(plan({ client: 'codex' }).skills, [{ path: codex }]);
  assert.deepEqual(readdirSync(cwd), []);
});

test('overrides and explicit imports determine where the prompt belongs', t => {
  const { plan, write } = fixture(t);
  write('AGENTS.override.md', '  \n');
  write('CLAUDE.md', '@./AGENTS.md\n');
  assert.deepEqual(plan().instructions, ['AGENTS.md']);
  write('AGENTS.override.md');
  assert.deepEqual(plan().instructions, ['AGENTS.override.md', 'CLAUDE.md']);
  write('CLAUDE.md', '@AGENTS.override.md\n');
  assert.deepEqual(plan().instructions, ['AGENTS.override.md']);
});

test('do not hide existing AGENTS files or mistake personal rules for project overrides', t => {
  const { plan, write } = fixture(t);
  write('../../.claude/CLAUDE.md');
  assert.deepEqual(plan().instructions, ['AGENTS.md']);
  write('AGENTS.md');
  const extra = '.claude/rules/shannon-thinking.md';
  assert.deepEqual(plan({ client: 'claude' }).instructions, [extra]);
  write('../CLAUDE.local.md');
  assert.deepEqual(plan().instructions, ['AGENTS.md', extra]);
  write('.claude/CLAUDE.md', '@../AGENTS.md\n');
  assert.deepEqual(plan().instructions, ['AGENTS.md']);
});

test('known Claude settings avoid duplicate or ineffective instructions', t => {
  const { plan, write } = fixture(t);
  const settings = instructionFiles => write('../../.claude/settings.json', JSON.stringify({
    pluginConfigs: { 'cc-plugin-agents-md@builtin': { options: { instructionFiles } } },
  }));
  write('CLAUDE.md');
  settings('claude-md-and-agents-md');
  assert.deepEqual(plan().instructions, ['AGENTS.md']);
  settings('managed-only');
  assert.throws(() => plan(), /--no-trigger/);
  assert.deepEqual(plan({ hint: false }).instructions, []);
});

test('the global plan uses the test HOME, shows overrides and refuses paths outside it', t => {
  const { home, env, write, plan } = fixture(t);
  env.CODEX_HOME = join(home, 'custom');
  write('../../custom/AGENTS.override.md');
  const result = plan({ scope: 'global' });
  assert.equal(result.root, home);
  assert.deepEqual(result.instructions, [join('custom', 'AGENTS.override.md'), join('.claude', 'CLAUDE.md')]);
  env.CLAUDE_CONFIG_DIR = join(home, '..', 'unexpected');
  assert.throws(() => plan({ scope: 'global' }), /选定范围/);
});

test('existing paths, markers and a dangling link are reported without writes', t => {
  const { cwd, plan, write, cli } = fixture(t);
  write(join(codex, 'keep'), 'important');
  mkdirSync(join(cwd, dirname(claude)), { recursive: true });
  symlinkSync('missing', join(cwd, claude), 'dir');
  write('AGENTS.md', START);
  write(RECORD, 'unexpected');
  assert.equal(preview(plan()).conflicts.length, 4);
  const result = cli('--dry-run', '--trigger');
  assert.equal(result.status, 1);
  assert.match(result.stderr, /冲突|已存在/);
  assert.equal(readFileSync(join(cwd, codex, 'keep'), 'utf8'), 'important');
  assert.equal(readFileSync(join(cwd, 'AGENTS.md'), 'utf8'), START);
});

test('never follow a linked parent folder when inspecting a destination', t => {
  const { cwd, home, plan } = fixture(t);
  symlinkSync(home, join(cwd, '.agents'), 'dir');
  assert.throws(() => plan(), /父路径/);
});

test('interactive and explicit selections agree, global prompt is opt-in', async () => {
  const answers = ['2', '1', '2', ''];
  const options = await select(parse([]), async () => answers.shift());
  assert.deepEqual(options, { scope: 'global', client: 'both', mode: 'copy', hint: false });
  assert.deepEqual(await select(parse(['--scope', 'global', '--mode', 'copy'])), options);
  assert.equal((await select(parse(['--client', 'codex']))).mode, 'copy');
  assert.throws(() => parse(['--trigger', '--no-trigger']), /冲突/);
  await assert.rejects(select(parse(['--client', 'claude', '--mode', 'symlink'])), /copy/);
});

test('dry run and invalid choices leave both roots intact', t => {
  const { home, cwd, cli } = fixture(t);
  const project = cli('--dry-run', '--scope', 'project', '--trigger');
  assert.equal(project.status, 0, project.stderr);
  assert.match(project.stdout, /AGENTS.md/);
  const global = cli('install', '--dry-run', '--scope', 'global');
  assert.equal(global.status, 0, global.stderr);
  assert.ok(global.stdout.includes(home));
  assert.doesNotMatch(global.stdout, /AGENTS.md/);
  assert.equal(cli('--client', 'unknown').status, 1);
  assert.deepEqual(readdirSync(home), ['parent']);
  assert.deepEqual(readdirSync(cwd), []);
});
