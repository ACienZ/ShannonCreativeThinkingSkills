import { inspect, readText, RECORD, START, END, trigger } from './layout.mjs';

export function preview(plan) {
  const { root, options, skills, instructions } = plan;
  const lines = [`安装范围  ${options.scope === 'project' ? '当前项目' : '个人全局'}  ${root}`];
  const conflicts = [];
  for (const { path, link } of skills) {
    lines.push(link ? `软链接    ${path} → ${link}` : `复制      ${path}/`);
    if (inspect(root, path) !== 'missing') conflicts.push(`${path} 已存在`);
  }
  for (const path of instructions) {
    const text = readText(root, path);
    lines.push(`${text === null ? '新建' : '追加'}指令  ${path}`);
    if (text?.includes(START) || text?.includes(END) || text?.includes(trigger)) {
      conflicts.push(`${path} 已有触发指令或标记`);
    }
  }
  if (instructions.length) lines.push(`短指令    ${trigger}`);
  else lines.push('指令文件  保持不变');
  lines.push(`安装记录  ${RECORD}`);
  if (inspect(root, RECORD) !== 'missing') conflicts.push(`${RECORD} 已存在`);
  return { lines, conflicts };
}
