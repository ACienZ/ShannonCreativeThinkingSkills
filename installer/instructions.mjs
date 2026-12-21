import { START, END } from './layout.mjs';
import { digest } from './payload.mjs';

const block = (text, nl) => [START, text, END, ''].join(nl);

// 记录自己添加的分隔换行。用户文件本身的字节、旧结尾和后加的文字不归安装器管理。
export function insert(path, original, text) {
  const input = original ?? '';
  if (input.includes(START) || input.includes(END) || input.includes(text)) {
    throw new Error(`${path} 已有触发指令或不明标记。`);
  }
  const nl = input.match(/\r?\n/)?.[0] ?? '\n';
  const prefix = input && !input.endsWith('\n') ? nl : '';
  const content = block(text, nl);
  return {
    output: input + prefix + content,
    entry: { path, created: original === null, prefix, hash: digest(content) },
  };
}

export function revise(entry, input, text) {
  const { path, created, prefix, hash } = entry;
  const fail = () => { throw new Error(`${path} 的触发段落已变动，请备份后核对原标记。`); };
  if (input === null || typeof created !== 'boolean' || !['', '\n', '\r\n'].includes(prefix)) fail();
  if (input.split(START).length !== 2 || input.split(END).length !== 2) fail();
  const start = input.indexOf(START);
  const end = input.indexOf(END) + END.length;
  const nl = input.startsWith('\r\n', end) ? '\r\n' : '\n';
  const previous = input.slice(start, end + nl.length);
  if (end < start || !previous.endsWith(nl) || digest(previous) !== hash) fail();
  if (start && input[start - 1] !== '\n') fail();
  const before = input.slice(0, start);
  const after = input.slice(end + nl.length);
  if (text === null) {
    // 若原文件无结尾换行，卸载时还原。若之后又写了内容，保留分隔换行。
    const output = !after && prefix && before.endsWith(prefix)
      ? before.slice(0, -prefix.length) : before + after;
    return { output: created && !output ? null : output };
  }
  const content = block(text, nl);
  return { output: before + content + after, entry: { ...entry, hash: digest(content) } };
}
