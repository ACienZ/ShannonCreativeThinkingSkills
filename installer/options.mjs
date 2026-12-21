import { parseArgs } from 'node:util';

export const help = `Shannon Thinking · 安装与管理

  shannon-thinking [install] [选项]
  shannon-thinking update|uninstall [--scope project|global] [--dry-run | --yes]

  --client codex|claude|both    选择客户端，默认两者
  --scope project|global       当前目录或个人目录，默认当前目录
  --mode symlink|copy          双客户端默认共享一份，也能独立复制
  --trigger / --no-trigger     添加或跳过短指令，默认跳过
  --dry-run                    按给定选项预览，不进入交互、不写入
  --yes                        接受预览，按参数和默认值执行
  -h, --help                   查看帮助
  -v, --version                查看安装器版本

无参数启动交互选择。输入 q 或不确认可取消。更新和卸载沿用已有安装记录。`;

export function parse(args) {
  const { values, positionals, tokens } = parseArgs({
    args, allowPositionals: true, tokens: true,
    options: {
      client: { type: 'string' }, scope: { type: 'string' }, mode: { type: 'string' },
      trigger: { type: 'boolean' }, 'no-trigger': { type: 'boolean' },
      'dry-run': { type: 'boolean' }, yes: { type: 'boolean' },
      help: { type: 'boolean', short: 'h' }, version: { type: 'boolean', short: 'v' },
    },
  });
  const action = positionals[0] ?? 'install';
  if (positionals.length > 1 || !['install', 'update', 'uninstall'].includes(action)) {
    throw new Error('未知命令，请用 --help 查看用法。');
  }
  if (values['dry-run'] && values.yes) throw new Error('--dry-run 和 --yes 不能同时使用。');
  if (action !== 'install' && ['client', 'mode', 'trigger', 'no-trigger'].some(k => k in values)) {
    throw new Error('更新和卸载只需指定 --scope，其他设置沿用安装记录。');
  }
  const seen = new Set();
  for (const token of tokens.filter(t => t.kind === 'option')) {
    const name = token.name === 'no-trigger' ? 'trigger' : token.name;
    if (seen.has(name)) throw new Error(`选项 --${name} 重复或冲突。`);
    seen.add(name);
  }
  return { ...values, action };
}

export async function select(values, ask) {
  async function choose(label, given, choices, labels) {
    if (given !== undefined) {
      if (!choices.includes(given)) throw new Error(`${label}只允许 ${choices.join(' / ')}。`);
      return given;
    }
    if (!ask) return choices[0];
    const items = labels.map((item, i) => `${i + 1}) ${item}`).join('   ');
    while (true) {
      const reply = await ask(`${label}   ${items}  [1] `);
      if (!reply) return choices[0];
      if (choices.includes(reply)) return reply;
      if (/^[1-9]$/.test(reply) && choices[Number(reply) - 1]) return choices[Number(reply) - 1];
    }
  }
  const scope = await choose('安装范围', values.scope, ['project', 'global'], ['当前目录', '个人全局']);
  if (values.action !== 'install') return { scope };
  const client = await choose('客户端', values.client, ['both', 'codex', 'claude'],
                              ['两者', 'Codex', 'Claude Code']);
  const mode = client === 'both'
    ? await choose('保存方式', values.mode, ['symlink', 'copy'], ['共享一份，使用相对软链接', '各存一份'])
    : await choose('单客户端保存方式', values.mode ?? 'copy', ['copy'], ['复制']);
  const choice = values.trigger ? 'yes' : values['no-trigger'] ? 'no' : undefined;
  const hint = await choose('要添加短触发指令吗？', choice, ['no', 'yes'], ['跳过', '添加']);
  return { scope, client, mode, hint: hint === 'yes' };
}
