# 模块职责与内部接口

核心 Skill、安装器和实验工具各自独立。安装器负责复制 Skill 及管理客户端指令，实验工具在临时项目中加载副本。用户运行 Skill 时不依赖这两个模块。

## 独立 Skill

客户端根据 [SKILL.md](../../skills/shannon-thinking/SKILL.md) 的名称和描述发现 Skill，显式调用或自动选择后加载正文。入口引导 Agent 根据任务选择探索深度、执行并验证。已有约束和工具权限仍由客户端及用户决定。

[方法](../../skills/shannon-thinking/references/methods.md)、[案例](../../skills/shannon-thinking/references/cases.md)和[演讲原文](../../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)通过相对路径访问。分发时必须保留四个文件的目录关系。Skill 本身不写入安装配置。

## 安装计划与预览

| 模块 | 输入 | 输出与异常 |
| --- | --- | --- |
| [命令入口](../../installer/cli.mjs)和[参数解析](../../installer/options.mjs) | 操作、命令行选项及交互回答 | 生成安装范围、客户端、保存方式和指令选择。冲突参数报错，输入 `q` 取消。 |
| [路径解析](../../installer/layout.mjs) | 选项、工作目录、用户目录、已有规则 | 决定真实目录、相对链接及指令文件。逐层检查父路径，拒绝经链接写出目标范围。 |
| [预览](../../installer/preview.mjs)和[安装计划](../../installer/lifecycle.mjs) | 目标路径、包内内容和已有记录 | `prepare` 返回预览、变更前后内容及待清理目录。发现同名目录、断链、标记或记录冲突时停止。 |

[配置参考](../user/configuration.md)定义参数、默认路径和触发指令。双客户端安装时，若 Claude Code 直接加载、链接或显式导入同一个 Codex 指令文件，安装器可复用该文件。无法确认共享时，单独选择 Claude Code 规则位置，避免新建文件改变原加载顺序。组织策略、启动参数和多层导入可能影响实际效果。

## 写入与回退

1. 用户确认后，`apply` 调用[文件准备模块](../../installer/payload.mjs)。固定版本的 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/api.md) 将包内 Skill 复制到临时目录。程序逐字节比对四个文件并清理临时目录。卸载不需要此步骤。
2. [短指令模块](../../installer/instructions.mjs)记录原文件是否存在、追加的换行和标记段的校验值，保留用户在管理段外的内容。
3. 写入前重新计算计划。如果与已确认的计划不同，停止操作。[写入模块](../../installer/transaction.mjs)通过目录锁避免安装器并发操作同一范围，逐项检查文件原内容，在同一目录内写入临时文件再改名，最后写安装记录。
4. 发生可捕获异常时，按相反顺序恢复已写的文件。若文件已经被其他程序改动，保留现场并报告路径。断电、进程被强制终止及第三方并发写入不在自动恢复保证之内。

## 更新与卸载

`.shannon-thinking/install.json` 保存记录格式版本、包版本、安装选项、相对路径、文件校验值、指令标记及安装器创建的目录。记录中不保存完整用户指令。安装器自行计算允许处理的路径，拒绝未知记录、被修改的受管文件及不匹配的链接或标记。

- **更新** 沿用已记录的选项，使用当前安装包中的文件。指令位置改变时暂停，切换选项需卸载后重新安装。
- **卸载** 仅移除原位置中内容匹配的受管文件与指令段。保留原有文件、标记外修改、新增覆盖规则及非空目录。

## 实验工具

[固定题库](../../tests/behavior/README.md)与[单题评测](../../tests/skill_eval/README.md)共用临时项目和客户端事件检查。提问版与混合版只改临时副本。

单题评测输入 Markdown 题面和 TOML 配置，可单独提供仅供评审查阅的材料。每个批次在 `tests/skill_eval/runs/` 下保存快照、逐次记录、`report.md` 和 `answers.md`。完成筛选或对照返回 0，会话中断返回 1，配置或环境检查失败返回 2。
