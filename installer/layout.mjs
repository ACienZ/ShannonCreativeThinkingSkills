import { lstatSync, readFileSync, realpathSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, isAbsolute, join, relative, resolve, sep } from 'node:path';

export const NAME = 'shannon-thinking';
export const RECORD = '.shannon-thinking/install.json';
export const START = '<!-- shannon-thinking:start -->';
export const END = '<!-- shannon-thinking:end -->';
export const trigger = readFileSync(new URL('./trigger.md', import.meta.url), 'utf8').trim();
export const version = JSON.parse(readFileSync(new URL('../package.json', import.meta.url))).version;

// 只处理选定范围内的路径。逐级 lstat，不能通过父目录的链接写到别处。
export function inspect(root, file) {
  const local = relative(root, resolve(root, file));
  if (!local || isAbsolute(local) || local.split(sep)[0] === '..') {
    throw new Error(`路径不在选定范围内，已停止：${file}`);
  }
  const parts = local.split(sep);
  let path = root;
  for (const [i, part] of parts.entries()) {
    path = join(path, part);
    const stat = lstatSync(path, { throwIfNoEntry: false });
    if (!stat) return 'missing';
    if (i === parts.length - 1) {
      if (stat.isSymbolicLink()) return 'link';
      if (stat.isDirectory()) return 'directory';
      return stat.isFile() ? 'file' : 'other';
    }
    if (!stat.isDirectory()) throw new Error(`父路径是链接或非目录，已停止：${path}`);
  }
}

export function readText(root, file) {
  const kind = inspect(root, file);
  if (kind === 'missing') return null;
  if (kind !== 'file') throw new Error(`需要普通文件，已保留原路径：${file}`);
  const bytes = readFileSync(join(root, file));
  const text = bytes.toString('utf8');
  if (!Buffer.from(text).equals(bytes) || text.includes('\0')) {
    throw new Error(`文件不是 UTF-8 文本，已保留原内容：${file}`);
  }
  return text;
}

function codexRules(root, base = '') {
  const override = join(base, 'AGENTS.override.md');
  return readText(root, override)?.trim() ? override : join(base, 'AGENTS.md');
}

function ancestorHas(root, names, home) {
  for (let dir = dirname(root); dir !== root; dir = dirname(dir)) {
    // ~/.claude/CLAUDE.md 是个人规则，会与项目 AGENTS.md 同时生效。
    if (names.some(name => !(dir === home && name === '.claude/CLAUDE.md')
        && lstatSync(join(dir, name), { throwIfNoEntry: false }))) return true;
    if (dir === dirname(dir)) break;
  }
  return false;
}

function importsFile(source, body, target) {
  // 忽略示例代码块。只把明确指向同一文件的独立 @ 导入当成共享。
  const lines = body.replace(/```[\s\S]*?```|~~~[\s\S]*?~~~/g, '').split(/\r?\n/);
  return lines.some(line => {
    const path = line.trim().match(/^@([^\s]+)$/)?.[1];
    return path && resolve(dirname(source), path) === resolve(target);
  });
}

const claudeProjectFiles = ['CLAUDE.md', '.claude/CLAUDE.md', 'CLAUDE.local.md'];
const extraRule = '.claude/rules/shannon-thinking.md';

function projectRules(root, client, home, env) {
  const codex = client !== 'claude' ? codexRules(root) : null;
  if (client === 'codex') return [codex];

  const config = env.CLAUDE_CONFIG_DIR || join(home, '.claude');
  let policy;
  try {
    const settings = JSON.parse(readFileSync(join(config, 'settings.json'), 'utf8'));
    policy = settings.pluginConfigs?.['cc-plugin-agents-md@builtin']?.options?.instructionFiles;
  } catch (error) {
    if (error.code !== 'ENOENT') throw new Error('无法核对 Claude 项目指令设置，请检查 settings.json。');
  }
  if (policy === 'managed-only') throw new Error('Claude 只加载组织指令。可使用 --no-trigger 仅安装文件。');
  const existing = claudeProjectFiles.filter(file => inspect(root, file) !== 'missing');
  if (codex === 'AGENTS.md' && policy === 'claude-md-and-agents-md') return [codex];
  if (codex && existing.some(file => inspect(root, file) === 'link'
      && inspect(root, codex) === 'file'
      && realpathSync(join(root, file)) === join(root, codex))) return [codex];
  if (codex && existing.some(file => importsFile(file, readText(root, file), codex))) {
    return [codex];
  }
  if (existing.length) return [codex, existing[0]].filter(Boolean);
  const upstream = ancestorHas(root, claudeProjectFiles, home);
  if (codex === 'AGENTS.md' && !upstream && policy !== 'claude-md') return [codex];

  // Claude 优先读 CLAUDE.md。新建它可能让用户原有 AGENTS.md 失效。
  const keepAgents = inspect(root, 'AGENTS.md') !== 'missing' || ancestorHas(root, ['AGENTS.md'], home);
  const claude = keepAgents || upstream || codex ? extraRule : 'CLAUDE.md';
  return [codex, claude].filter(Boolean);
}

// 卸载时用户可能已新建覆盖文件。只找原来的标记，记录本身不能指定任意文件。
function originalRules(paths, { client, scope, hint }, codexHome, claudeHome) {
  const pending = [...paths];
  const conflict = () => { throw new Error('安装记录与允许的指令路径不一致。'); };
  if (hint && client !== 'claude') {
    const codex = ['AGENTS.md', 'AGENTS.override.md'].map(file => join(codexHome, file));
    if (!codex.includes(pending.shift())) conflict();
  }
  const shared = client === 'both' && scope === 'project' && !pending.length;
  if (hint && client !== 'codex' && !shared) {
    const claude = scope === 'project' ? [...claudeProjectFiles, extraRule] : [join(claudeHome, 'CLAUDE.md')];
    if (!claude.includes(pending.shift())) conflict();
  }
  if (pending.length) conflict();
  return paths;
}

export function rootFor(scope, context = {}) {
  return realpathSync(scope === 'global' ? context.home ?? homedir() : context.cwd ?? process.cwd());
}

export function layout(options, context = {}, uninstallPaths) {
  const { client, scope, mode, hint } = options;
  const home = context.home ?? homedir();
  const env = context.env ?? process.env;
  const root = rootFor(scope, context);
  const config = (variable, fallback) => scope === 'global' && env[variable]
    ? relative(root, resolve(env[variable])) : fallback;
  const claudeHome = config('CLAUDE_CONFIG_DIR', '.claude');
  const codexHome = config('CODEX_HOME', scope === 'global' ? '.codex' : '');
  const codexPath = join('.agents', 'skills', NAME);
  const claudePath = join(claudeHome, 'skills', NAME);
  const skills = [];
  if (client !== 'claude') skills.push({ path: codexPath });
  if (client !== 'codex') {
    const link = client === 'both' && mode === 'symlink';
    skills.push(link ? { path: claudePath, link: relative(dirname(claudePath), codexPath) }
                     : { path: claudePath });
  }
  let instructions = [];
  if (uninstallPaths) {
    instructions = originalRules(uninstallPaths, options, codexHome, claudeHome);
  } else if (hint && scope === 'project') {
    instructions = projectRules(root, client, realpathSync(home), env);
  } else if (hint && scope === 'global') {
    if (client !== 'claude') instructions.push(codexRules(root, codexHome));
    if (client !== 'codex') instructions.push(join(claudeHome, 'CLAUDE.md'));
  }
  const paths = [RECORD, ...skills.map(s => s.path), ...instructions];
  if (new Set(paths).size !== paths.length) throw new Error('两个目标路径重叠，请核对客户端配置。');
  for (const path of paths) inspect(root, path);
  return { root, options, skills, instructions };
}
