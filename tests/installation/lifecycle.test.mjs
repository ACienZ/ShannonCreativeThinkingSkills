import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { chmodSync, existsSync, linkSync, lstatSync, mkdirSync, mkdtempSync,
         readFileSync, readdirSync, readlinkSync, realpathSync, renameSync, rmSync, statSync,
         symlinkSync, unlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { NAME, RECORD, START, END, trigger } from '../../installer/layout.mjs';
import { prepare, apply } from '../../installer/lifecycle.mjs';
import { bundled, digest, files } from '../../installer/payload.mjs';

const cli = fileURLToPath(new URL('../../installer/cli.mjs', import.meta.url));
const defaults = { scope: 'project', client: 'both', mode: 'symlink', hint: true };
const codex = join('.agents', 'skills', NAME);
const claude = join('.claude', 'skills', NAME);
const skillFile = join(codex, 'SKILL.md');
const bundle = bundled();

function workspace(t) {
  const base = realpathSync(mkdtempSync(join(tmpdir(), 'shannon-lifecycle-')));
  t.after(() => rmSync(base, { recursive: true, force: true }));
  const home = join(base, 'home');
  const cwd = join(base, 'project');
  const other = join(base, 'other');
  for (const path of [home, cwd, other]) mkdirSync(path);
  const context = { home, cwd, env: {} };
  const path = relative => join(cwd, relative);
  const read = file => readFileSync(path(file), 'utf8');
  const write = (file, content) => {
    mkdirSync(dirname(path(file)), { recursive: true });
    writeFileSync(path(file), content);
  };
  const plan = (action = 'install', overrides = {}) =>
    prepare({ action, options: { ...defaults, ...overrides } }, bundle, context);
  const run = (action, overrides) => apply(plan(action, overrides), bundle, context);
  const invoke = (...args) => spawnSync(process.execPath, [cli, ...args], {
    cwd, encoding: 'utf8', env: { HOME: home, PATH: process.env.PATH },
  });
  return { base, home, cwd, other, path, read, write, context, plan, run, invoke };
}

test('real Skills API, relative link, move as a unit, repeat and uninstall', async t => {
  const w = workspace(t);
  await w.run('install');
  assert.equal(readlinkSync(w.path(claude)), join('..', '..', codex));
  assert.equal(realpathSync(w.path(claude)), w.path(codex));
  assert.deepEqual(readdirSync(w.path(codex)), ['SKILL.md', 'references']);
  for (const file of files) {
    assert.ok(readFileSync(w.path(join(claude, file))).equals(bundle.files[file]));
  }
  assert.equal(w.read('AGENTS.md').split(START).length, 2);
  assert.equal(w.plan('install').changes.length, 0);
  assert.equal(w.plan('update').changes.length, 0);
  assert.deepEqual(readdirSync(w.home), []);
  assert.deepEqual(readdirSync(w.other), []);
  const moved = join(w.other, 'moved');
  renameSync(w.cwd, moved);
  w.context.cwd = moved;
  assert.equal(realpathSync(join(moved, claude)), join(moved, codex));
  await w.run('uninstall');
  assert.deepEqual(readdirSync(moved), []);
});

test('copy creates independent files and editing just one stops the entire uninstall', async t => {
  const w = workspace(t);
  await w.run('install', { mode: 'copy' });
  const file = join(claude, 'SKILL.md');
  assert.ok(!lstatSync(w.path(claude)).isSymbolicLink());
  w.write(file, 'personal');
  assert.notEqual(w.read(skillFile), 'personal');
  for (const action of ['update', 'uninstall']) assert.throws(() => w.plan(action), /手改/);
  assert.equal(w.read(file), 'personal');
  assert.ok(existsSync(w.path(RECORD)));
  assert.throws(() => w.plan('install'), /选项不同/);
});

for (const original of ['', 'hello', 'A\nB\n', '甲\r\n乙', '\uFEFFtitle\r\n']) {
  test(`restore exact instruction bytes and mode for ${JSON.stringify(original)}`, async t => {
    const w = workspace(t);
    w.write('AGENTS.md', original);
    chmodSync(w.path('AGENTS.md'), 0o640);
    await w.run('install');
    const text = w.read('AGENTS.md');
    assert.ok(text.startsWith(original) && text.includes(trigger));
    if (original.includes('\r\n')) assert.ok(!text.replaceAll('\r\n', '').includes('\n'));
    assert.equal(statSync(w.path('AGENTS.md')).mode & 0o777, 0o640);
    await w.run('uninstall');
    assert.equal(w.read('AGENTS.md'), original);
    assert.equal(statSync(w.path('AGENTS.md')).mode & 0o777, 0o640);
  });
}

test('preserve user additions on both sides and inside the skill directory', async t => {
  const w = workspace(t);
  w.write('AGENTS.md', 'keep');
  await w.run();
  w.write('AGENTS.md', 'first\n' + w.read('AGENTS.md') + 'last\n');
  w.write(join(codex, 'my-notes.md'), 'mine');
  assert.equal(w.plan('update').changes.length, 0);
  await w.run('uninstall');
  assert.equal(w.read('AGENTS.md'), 'first\nkeep\nlast\n');
  assert.deepEqual(readdirSync(w.path(codex)), ['my-notes.md']);
  assert.ok(!existsSync(w.path(claude)));
});

test('an edited marker, altered sentence or duplicated block prevents overwriting', async t => {
  const w = workspace(t);
  await w.run();
  const text = w.read('AGENTS.md');
  for (const edited of [text + text, text.replace(END, ''), text.replace(trigger, 'my instructions')]) {
    w.write('AGENTS.md', edited);
    assert.throws(() => w.plan('uninstall'), /触发段落/);
    assert.equal(w.read('AGENTS.md'), edited);
  }
});

test('a link pointing elsewhere, even if dangling, is not removed', async t => {
  const w = workspace(t);
  await w.run();
  unlinkSync(w.path(claude));
  symlinkSync('missing', w.path(claude), 'dir');
  assert.throws(() => w.plan('uninstall'), /软链接/);
  assert.equal(readlinkSync(w.path(claude)), 'missing');
});

test('do not replace shared inodes, linked instructions or unrecognized bytes', t => {
  const w = workspace(t);
  const elsewhere = join(w.other, 'instructions');
  writeFileSync(elsewhere, 'untouched');
  linkSync(elsewhere, w.path('AGENTS.md'));
  assert.throws(() => w.plan(), /硬链接/);
  unlinkSync(w.path('AGENTS.md'));
  symlinkSync(elsewhere, w.path('AGENTS.md'));
  assert.throws(() => w.plan(), /普通文件/);
  unlinkSync(w.path('AGENTS.md'));
  w.write('AGENTS.md', Buffer.from([0xff, 0x00]));
  assert.throws(() => w.plan(), /UTF-8/);
  assert.equal(readFileSync(elsewhere, 'utf8'), 'untouched');
  assert.deepEqual(readdirSync(w.cwd), ['AGENTS.md']);
});

test('an installation record cannot redirect deletion to another file', async t => {
  const w = workspace(t);
  await w.run();
  const record = JSON.parse(w.read(RECORD));
  w.write('important.md', 'keep');
  record.instructions[0].path = 'important.md';
  w.write(RECORD, JSON.stringify(record));
  assert.throws(() => w.plan('uninstall'), /不一致/);
  assert.equal(w.read('important.md'), 'keep');
});

test('uninstall checks the original marker after new client instructions take precedence', async t => {
  const w = workspace(t);
  w.write('AGENTS.md', 'before');
  await w.run();
  w.write('AGENTS.override.md', 'later override');
  w.write('CLAUDE.md', 'later Claude instructions');
  assert.throws(() => w.plan('update'), /不一致/);
  await w.run('uninstall');
  assert.equal(w.read('AGENTS.md'), 'before');
  assert.equal(w.read('AGENTS.override.md'), 'later override');
  assert.equal(w.read('CLAUDE.md'), 'later Claude instructions');
});

test('changed Claude settings do not prevent removing the original rule', async t => {
  const w = workspace(t);
  w.write('AGENTS.md', 'unrelated');
  await w.run('install', { client: 'claude', mode: 'copy' });
  const rule = '.claude/rules/shannon-thinking.md';
  assert.ok(w.read(rule).includes(trigger));
  const config = join(w.home, '.claude');
  mkdirSync(config);
  writeFileSync(join(config, 'settings.json'), 'incomplete config');
  assert.throws(() => w.plan('update'), /settings.json/);
  await w.run('uninstall');
  assert.deepEqual(readdirSync(w.cwd), ['AGENTS.md']);
  assert.equal(w.read('AGENTS.md'), 'unrelated');
  assert.equal(readFileSync(join(config, 'settings.json'), 'utf8'), 'incomplete config');
});

test('a malformed or expanded record is rejected before any deletion', async t => {
  const w = workspace(t);
  await w.run();
  const original = JSON.parse(w.read(RECORD));
  for (const bad of [
    { version: 'bogus' }, { extra: true }, { instructions: [null] }, { createdDirs: ['../other'] },
    { options: { ...original.options, client: 'codex' } }, { files: null },
    { instructions: [{ ...original.instructions[0], path: '/important.md' }] },
  ]) {
    w.write(RECORD, JSON.stringify({ ...original, ...bad }));
    assert.throws(() => w.plan('uninstall'), /冲突|不一致/);
    assert.ok(w.read(skillFile).includes('shannon-thinking'));
    assert.ok(w.read('AGENTS.md').includes(trigger));
    assert.ok(existsSync(w.other));
  }
});

test('non-default global directories stay within HOME and preserve new overrides', async t => {
  const w = workspace(t);
  const codexHome = join(w.home, 'custom-codex');
  const claudeHome = join(w.home, 'custom-claude');
  w.context.env = { CODEX_HOME: codexHome, CLAUDE_CONFIG_DIR: claudeHome };
  await w.run('install', { scope: 'global' });
  const override = join(codexHome, 'AGENTS.override.md');
  writeFileSync(override, 'new');
  assert.ok(existsSync(join(claudeHome, 'CLAUDE.md')));
  assert.equal(realpathSync(join(claudeHome, 'skills', NAME)), join(w.home, codex));
  await w.run('uninstall', { scope: 'global' });
  assert.deepEqual(readdirSync(w.home), ['custom-codex']);
  assert.deepEqual(readdirSync(codexHome), ['AGENTS.override.md']);
  assert.equal(readFileSync(override, 'utf8'), 'new');
  assert.deepEqual(readdirSync(w.cwd), []);
});

test('a previously verified version upgrades while keeping all unrelated edits', async t => {
  const w = workspace(t);
  await w.run();
  const record = JSON.parse(w.read(RECORD));
  record.version = '0.0.1';
  w.write(skillFile, 'earlier file');
  record.files['SKILL.md'] = digest('earlier file');
  const oldBlock = w.read('AGENTS.md').replace(trigger, 'previous trigger');
  record.instructions[0].hash = digest(oldBlock);
  w.write('AGENTS.md', 'keep this\n' + oldBlock);
  w.write(RECORD, JSON.stringify(record));
  await w.run('update');
  assert.ok(w.read('AGENTS.md').includes(trigger));
  assert.ok(w.read('AGENTS.md').startsWith('keep this\n'));
  assert.equal(w.read(skillFile), bundle.files['SKILL.md'].toString());
  assert.equal(w.plan('update').changes.length, 0);
  await w.run('uninstall');
  assert.equal(w.read('AGENTS.md'), 'keep this\n');
});

test('interrupted install rolls back the old instructions and all new files', async t => {
  const w = workspace(t);
  w.write('AGENTS.md', 'must survive\r\n');
  w.context.afterWrite = file => {
    if (file === 'AGENTS.md') throw new Error('simulated write failure');
  };
  await assert.rejects(w.run(), /已回退/);
  assert.deepEqual(readdirSync(w.cwd), ['AGENTS.md']);
  assert.equal(w.read('AGENTS.md'), 'must survive\r\n');
});

test('failed uninstall restores both the symlink and the four real files', async t => {
  const w = workspace(t);
  await w.run();
  const first = w.read(RECORD);
  w.context.afterWrite = file => {
    if (file === RECORD) throw new Error('simulated failure on last change');
  };
  await assert.rejects(w.run('uninstall'), /已回退/);
  assert.equal(w.read(RECORD), first);
  assert.equal(realpathSync(w.path(claude)), w.path(codex));
  assert.equal(w.plan('update').changes.length, 0);
});

test('changes during confirmation or during a write are never silently replaced', async t => {
  const w = workspace(t);
  w.write('AGENTS.md', 'initial');
  const before = w.plan();
  w.write('AGENTS.md', 'new');
  await assert.rejects(apply(before, bundle, w.context), /变化/);
  assert.equal(w.read('AGENTS.md'), 'new');
  w.context.afterWrite = file => {
    if (file === skillFile) w.write('AGENTS.md', 'changed again');
  };
  await assert.rejects(w.run(), /变化/);
  assert.deepEqual(readdirSync(w.cwd), ['AGENTS.md']);
  assert.equal(w.read('AGENTS.md'), 'changed again');
});

test('failure while rolling back identifies the file changed independently', async t => {
  const w = workspace(t);
  w.context.afterWrite = file => {
    if (file === skillFile) {
      w.write(file, 'concurrent edit');
      throw new Error('interrupt');
    }
  };
  await assert.rejects(w.run(), /请手动核对 .*SKILL.md/);
  assert.equal(w.read(skillFile), 'concurrent edit');
});

test('failed staging, bad content and a busy lock cannot partially deploy', async t => {
  const w = workspace(t);
  w.context.install = async () => ({ failed: [{ message: 'simulated failure' }] });
  await assert.rejects(w.run(), /simulated failure/);
  assert.deepEqual(readdirSync(w.cwd), []);
  w.context.install = async (_, options) => {
    assert.equal(options.lockfile || options.telemetry || options.gitignore, false);
    for (const file of files) {
      const path = join(options.cwd, codex, file);
      mkdirSync(dirname(path), { recursive: true });
      writeFileSync(path, 'unexpected');
    }
    return { failed: [], installed: [{}] };
  };
  await assert.rejects(w.run(), /校验失败/);
  assert.deepEqual(readdirSync(w.cwd), []);
  delete w.context.install;
  mkdirSync(w.path('.shannon-thinking/install.lock'), { recursive: true });
  await assert.rejects(w.run(), /EEXIST/);
  assert.deepEqual(readdirSync(w.cwd), ['.shannon-thinking']);
  assert.deepEqual(readdirSync(w.path('.shannon-thinking')), ['install.lock']);
});

test('CLI protects real project files, supports each client and requires consent', t => {
  const w = workspace(t);
  assert.equal(w.invoke('install', '--trigger').status, 1);
  assert.equal(w.invoke('--yes', '--dry-run').status, 1);
  assert.deepEqual(readdirSync(w.cwd), []);
  for (const client of ['codex', 'claude']) {
    const result = w.invoke('install', '--client', client, '--trigger', '--yes');
    assert.equal(result.status, 0, result.stderr);
    assert.equal(existsSync(w.path(codex)), client === 'codex');
    assert.equal(existsSync(w.path(claude)), client === 'claude');
    assert.equal(w.invoke('update', '--yes').status, 0);
    assert.equal(w.invoke('uninstall', '--dry-run').status, 0);
    assert.ok(existsSync(w.path(RECORD)));
    assert.equal(w.invoke('uninstall', '--yes').status, 0);
    assert.deepEqual(readdirSync(w.cwd), []);
  }
});

test('global install uses only the disposable HOME and respects default opt-out', t => {
  const w = workspace(t);
  for (const args of [[], ['--trigger']]) {
    const first = w.invoke('install', '--scope', 'global', ...args, '--yes');
    assert.equal(first.status, 0, first.stderr);
    assert.equal(existsSync(join(w.home, '.codex/AGENTS.md')), Boolean(args.length));
    assert.equal(existsSync(join(w.home, '.claude/CLAUDE.md')), Boolean(args.length));
    assert.ok(existsSync(join(w.home, codex, 'SKILL.md')));
    assert.equal(realpathSync(join(w.home, claude)), join(w.home, codex));
    assert.deepEqual(readdirSync(w.cwd), []);
    assert.deepEqual(readdirSync(w.other), []);
    assert.equal(w.invoke('uninstall', '--scope', 'global', '--yes').status, 0);
    assert.deepEqual(readdirSync(w.home), []);
  }
});
