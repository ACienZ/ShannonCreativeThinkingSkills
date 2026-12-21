# 谁把什么交给下一步

## 不用安装器时

在 Codex 输入 `$shannon-thinking 请找出日报漏行的原因`。客户端把任务和已有约束交给 Agent。Agent 读取 [SKILL.md](../../skills/shannon-thinking/SKILL.md)，做一次能区分原因的验证，再按用户需要交付结果。缺少样本或权限时，指出哪一步还没有验证。

使用时可以只读入口。几个方案都依赖同一条可疑假设时，再看[方法](../../skills/shannon-thinking/references/methods.md)。测试通过仍可能答错时，再看[案例](../../skills/shannon-thinking/references/cases.md)。查出处时打开随包 PDF。独立副本必须保留相对路径。核心不会修改用户配置。

## 安装器怎样预览改动

从仓库根目录运行 `node installer/cli.mjs --dry-run --trigger`。例如在一个没有指令的空项目里选择两个客户端，会看到一个 Codex 目录、一个 Claude 相对链接、一份项目指令和一份安装记录。当前只显示计划，不写文件。

| 这一步 | 收到什么，交出什么 |
| --- | --- |
| [命令入口](../../installer/cli.mjs) 和 [选择项](../../installer/options.mjs) | 检查命令行选项，交互时补问未填的内容。输出 scope、client、mode 和 hint。参数冲突立即退出，输入 q 取消 |
| [路径选择](../../installer/layout.mjs) | 依据当前目录或个人目录解析真实根路径，并列出 Skill 目录、相对链接与需要处理的指令文件。逐层检查父目录，拒绝跨出目标范围 |
| [预览](../../installer/preview.mjs) | 根据这些路径列出操作、短指令和冲突。已有同名目录、断链、已有标记和未知安装记录都保留。发现冲突返回非零退出码 |

### 短句放在哪个文件

- 项目里 Codex 优先用非空的 `AGENTS.override.md`，其他情况用 `AGENTS.md`。
- 只选 Claude 时优先使用已有的项目指令。没有时通常用 `CLAUDE.md`。新建它若会让现有 `AGENTS.md` 被忽略，改用 `.claude/rules/shannon-thinking.md`，保留原有加载方式。
- 双选时尽量共用 `AGENTS.md`。现有 Claude 指令已明确导入同一文件或链接到同一文件时不用重复添加。需要单独补充时只追加本项目短句。根据个人设置中的 `instructionFiles` 和现有文件判断，不改客户端设置。组织策略、启动参数和复杂的间接导入可能影响实际加载。
- 全局安装的短句需要单独选择。默认目录分别是 `~/.codex/` 和 `~/.claude/`。自定义目录通过 `CODEX_HOME` 和 `CLAUDE_CONFIG_DIR` 定位，安装目标必须在选定的个人目录内。

[真实写入、升级和卸载](planning.md#已有内容和失败时怎么办)是下一步。用户包与实验目录各自独立。
