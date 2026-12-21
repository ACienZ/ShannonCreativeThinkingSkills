# 谁把什么交给下一步

## 不用安装器时

在 Codex 输入 `$shannon-thinking 请找出日报漏行的原因`。客户端把任务和已有约束交给 Agent。Agent 读取 [SKILL.md](../../skills/shannon-thinking/SKILL.md)，做一次能区分原因的验证，再按用户需要交付结果。缺少样本或权限时，指出哪一步还没有验证。

使用时可以只读入口。几个方案都依赖同一条可疑假设时，再看[方法](../../skills/shannon-thinking/references/methods.md)。测试通过仍可能答错时，再看[案例](../../skills/shannon-thinking/references/cases.md)。查出处时打开随包 PDF。独立副本必须保留相对路径。核心不会修改用户配置。

## 安装器怎样预览改动

从仓库根目录运行 `node installer/cli.mjs --dry-run --trigger`。例如在一个没有指令的空项目里选择两个客户端，会看到一个 Codex 目录、一个 Claude 相对链接、一份项目指令和一份安装记录。这里的 `--dry-run` 保证只看计划。实际安装要在交互预览后确认，或显式传入 `--yes`。

| 这一步 | 收到什么，交出什么 |
| --- | --- |
| [命令入口](../../installer/cli.mjs) 和 [选择项](../../installer/options.mjs) | 检查命令行选项，交互时补问未填的内容。输出 scope、client、mode 和 hint。参数冲突立即退出，输入 q 取消 |
| [路径选择](../../installer/layout.mjs) | 依据当前目录或个人目录解析真实根路径，并列出 Skill 目录、相对链接与需要处理的指令文件。逐层检查父目录，拒绝跨出目标范围 |
| [预览](../../installer/preview.mjs) | 根据这些路径列出操作、短指令和冲突。首次遇到同名目录、断链、已有标记和未知安装记录时保留现场。发现冲突返回非零退出码 |

### 短句放在哪个文件

- 项目里 Codex 优先用非空的 `AGENTS.override.md`，其他情况用 `AGENTS.md`。
- 只选 Claude 时优先使用已有的项目指令。没有时通常用 `CLAUDE.md`。新建它若会让现有 `AGENTS.md` 被忽略，改用 `.claude/rules/shannon-thinking.md`，保留原有加载方式。
- 双选时尽量共用 `AGENTS.md`。现有 Claude 指令已明确导入同一文件或链接到同一文件时不用重复添加。需要单独补充时只追加本项目短句。根据个人设置中的 `instructionFiles` 和现有文件判断，不改客户端设置。组织策略、启动参数和复杂的间接导入可能影响实际加载。
- 全局安装的短句需要单独选择。默认目录分别是 `~/.codex/` 和 `~/.claude/`。自定义目录通过 `CODEX_HOME` 和 `CLAUDE_CONFIG_DIR` 定位，安装目标必须在选定的个人目录内。

## 从确认到写入

假设在空项目为两个客户端选了共享，且同意添加短指令。Codex 从 `.agents/skills/shannon-thinking/` 读四个文件，Claude 从 `.claude/skills/shannon-thinking` 通过相对软链接读同一份内容。选复制时各有四个文件，只选一个客户端时放一份真实文件。

1. [安装计划](../../installer/lifecycle.mjs)的 `prepare` 接收操作、选项和包内文件。先核对全部目标，交出预览、每项变动前后的内容和要清理的目录。冲突时结束。没有变动时无需写入。
2. 确认后 `apply` 请[文件准备模块](../../installer/payload.mjs)用固定版本的 [Skills CLI 程序接口](https://github.com/vercel-labs/skills/blob/main/docs/api.md)把同版本 Skill 复制到临时目录。只读取清单中的四个文件，和包内原件逐字节核对。中转目录用完就清理。卸载无须中转。
3. [短指令模块](../../installer/instructions.mjs)只处理开始和结束标记之间的那一段。首次写入时记住原文件是否存在、补过什么换行以及段落的校验值。用户在标记外写的文字会保留。
4. 再算一遍计划，和确认时不同就停下。[写入模块](../../installer/transaction.mjs)用目录锁避免安装器同时操作同一范围。每次写入都再核对原内容。普通文件先在同目录写好再改名，最后处理记录。执行出错时按相反顺序恢复，若文件又被别人改了就保留现场并报告路径。

## 更新和卸载怎么知道哪些东西可以动

`.shannon-thinking/install.json` 位于所选范围根目录，记录格式版本、包版本、选项、相对路径、文件校验值、指令标记信息和本次新建的目录。它没有保存用户整份配置。安装器会自己计算合法路径，拒绝未知记录、手改的受管文件、改过的链接和无法核对的短句。

- `update` 沿用原选项，换成正在运行的包内版本。发现新指令改变了加载位置时停止，避免悄悄搬移。切换选项需先卸载再装。
- `uninstall` 只到原位置移除匹配的内容。保留原本存在的空文件、标记外的改动、后来增加的文件和非空目录。用户后来新建的覆盖规则不会被删。
- 自动回退只覆盖进程能够捕获的异常。断电或强制结束后若留下 `.shannon-thinking/install.lock`，先确认没有其他安装进程，再备份并核对文件。锁不提供对其他程序并发写入的绝对保护。
