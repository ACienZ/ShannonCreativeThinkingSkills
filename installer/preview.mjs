import { inspect, readText, RECORD, START, END, trigger } from './layout.mjs';

export function preview(plan, old = null, action = 'install', text = trigger) {
  const { root, options, skills, instructions } = plan;
  const remove = action === 'uninstall';
  const lines = [`安装范围  ${options.scope === 'project' ? '当前项目' : '个人全局'}  ${root}`];
  const conflicts = [];
  if (old) lines.push(`已装版本  ${old.version}`);
  for (const { path, link } of skills) {
    const label = remove ? '移除' : old ? '核对' : link ? '软链接' : '复制';
    lines.push(`${label}      ${path}${link ? ' → ' + link : '/'}`);
    if (!old && inspect(root, path) !== 'missing') conflicts.push(`${path} 已存在`);
  }
  for (const path of instructions) {
    const input = readText(root, path);
    const label = remove ? '移除' : old ? '核对' : input === null ? '新建' : '追加';
    lines.push(`${label}指令  ${path}`);
    if (!old && (input?.includes(START) || input?.includes(END) || input?.includes(text))) {
      conflicts.push(`${path} 已有触发指令或标记`);
    }
  }
  if (instructions.length) lines.push(remove ? '只移除安装器管理的短指令。' : `短指令    ${text}`);
  else lines.push('指令文件  保持不变');
  lines.push(`安装记录  ${RECORD}`);
  if (!old && inspect(root, RECORD) !== 'missing') conflicts.push(`${RECORD} 已存在`);
  return { lines, conflicts };
}
