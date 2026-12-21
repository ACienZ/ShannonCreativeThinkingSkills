#!/usr/bin/env node
import { createInterface } from 'node:readline/promises';
import { version } from './layout.mjs';
import { help, parse, select } from './options.mjs';
import { bundled } from './payload.mjs';
import { apply, prepare } from './lifecycle.mjs';

const cancelled = Symbol('cancelled');
async function main() {
  const values = parse(process.argv.slice(2));
  if (values.help) return console.log(help);
  if (values.version) return console.log(version);

  const interactive = !values['dry-run'] && !values.yes && process.stdin.isTTY && process.stdout.isTTY;
  const rl = interactive ? createInterface({ input: process.stdin, output: process.stdout }) : null;
  const ask = async prompt => {
    const value = (await rl.question(prompt)).trim().toLowerCase();
    if (value === 'q') throw cancelled;
    return value;
  };
  try {
    const label = { install: '安装', update: '更新', uninstall: '卸载' }[values.action];
    console.log(`Shannon Thinking ${version} · ${label}预览${rl ? '（输入 q 可取消）' : ''}`);
    const options = await select(values, rl ? ask : null);
    const bundle = bundled();
    const plan = prepare({ action: values.action, options }, bundle);
    console.log(plan.view.lines.join('\n'));
    if (!plan.changes.length) return console.log('已是当前版本，文件和设置没有变化。');
    if (values['dry-run']) return console.log('仅预览，未写入任何文件。');
    if (!values.yes) {
      if (!rl) throw new Error('需要交互确认。仅预览请加 --dry-run，确认执行请加 --yes。');
      if (!['y', 'yes', '是'].includes(await ask(`确认${label}吗？[y/N] `))) throw cancelled;
    }
    const warnings = await apply(plan, bundle);
    for (const warning of warnings) console.error(warning);
    console.log(`${label}完成。请新开会话。`);
    if (values.action !== 'uninstall') {
      const { client } = plan.target.options;
      if (client !== 'claude') console.log('Codex        $shannon-thinking 帮我找出日报漏行的原因');
      if (client !== 'codex') console.log('Claude Code  /shannon-thinking 帮我找出日报漏行的原因');
    }
  } finally {
    rl?.close();
  }
}

main().catch(error => {
  if (error === cancelled) return console.log('已取消。');
  console.error(error.message);
  process.exitCode = 1;
});
