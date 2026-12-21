#!/usr/bin/env node
import { createInterface } from 'node:readline/promises';
import { layout, version } from './layout.mjs';
import { help, parse, select } from './options.mjs';
import { preview } from './preview.mjs';

const cancelled = Symbol('cancelled');
async function main() {
  const values = parse(process.argv.slice(2));
  if (values.help) return console.log(help);
  if (values.version) return console.log(version);

  const interactive = !values['dry-run'] && process.stdin.isTTY && process.stdout.isTTY;
  const rl = interactive ? createInterface({ input: process.stdin, output: process.stdout }) : null;
  const ask = async prompt => {
    const value = (await rl.question(prompt)).trim().toLowerCase();
    if (value === 'q') throw cancelled;
    return value;
  };
  try {
    console.log(`Shannon Thinking ${version} · 安装预览`);
    const options = await select(values, rl ? ask : null);
    const { lines, conflicts } = preview(layout(options));
    console.log(lines.join('\n'));
    if (conflicts.length) {
      for (const conflict of conflicts) console.error(`冲突      ${conflict}。已保留。`);
      process.exitCode = 1;
    }
    console.log('仅预览，未写入任何文件。');
  } finally {
    rl?.close();
  }
}

main().catch(error => {
  if (error === cancelled) return console.log('已取消。');
  console.error(error.message);
  process.exitCode = 1;
});
