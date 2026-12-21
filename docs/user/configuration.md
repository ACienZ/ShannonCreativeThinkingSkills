# 安装选项与排障

先按[上手教程](getting-started.md)准备好 `pkg`。想知道会动哪些文件，可以先运行这条命令。它预览当前项目、两个客户端、共享一份、添加短指令的效果。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client both --mode symlink --trigger --dry-run
```

核对完毕，去掉末尾的 `--dry-run` 再运行，最后按 `y` 确认。只用 Codex 可以简写成下面这样。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client codex --no-trigger
```

## 这些选项是什么意思

| 选项 | 默认 | 什么时候改 |
| --- | --- | --- |
| `--scope` | `project`，运行命令时所在的目录 | 想在本机多个项目都能用，选 `global` |
| `--client` | `both`，两个都装 | 只用一个就选 `codex` 或 `claude` |
| `--mode` | 双客户端选 `symlink`，共享一份 | 不支持软链接、需要两份独立文件时选 `copy`。单客户端固定用复制 |
| `--no-trigger` | 跳过短指令 | 希望 Agent 遇到困难时主动考虑调用，选 `--trigger` |
| `--dry-run` | 关闭 | 只看计划，省略的选项按默认值处理。npx 仍可能写自己的缓存 |
| 安装器的 `--yes` | 关闭 | 放在 `shannon-thinking` 后面会跳过安装器确认，按参数和默认值执行。不能和 `--dry-run` 同用 |

不带这些选项时，安装器会逐项询问。查看帮助或安装器版本可以在 `shannon-thinking` 后加 `--help` 或 `--version`。更新和卸载只接受范围、预览和确认选项，见[更新或卸载](getting-started.md#更新或卸载)。

## 文件放在哪里

下表是默认位置。最后一层 `shannon-thinking/` 里面直接放 `SKILL.md` 和 `references/`。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/shannon-thinking/` | `~/.agents/skills/shannon-thinking/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/shannon-thinking/` | `~/.claude/skills/shannon-thinking/` |

**软链接可以当作指向文件夹的快捷方式。** 选共享时，文件保存在 Codex 那一列对应的位置，Claude 的入口指向它。从任一入口修改，另一边也会看到。整个项目一起移动仍然有效。只复制 Claude 的链接到别处，目标可能就找不到了。

安装器在项目根目录或个人目录下另存一份 `.shannon-thinking/install.json`，用来记录版本和它写了什么。想把项目安装交给同事一起用，要同时带上真实目录、链接、安装记录和选中的项目指令。不要把个人全局配置放进项目。

## 短指令会改哪个文件

- 项目里，Codex 通常读 `AGENTS.md`。有非空的 `AGENTS.override.md` 时，安装器选择后者。
- 同时选择两边时，能共用一个项目文件就只写一次。根据[Claude Code 的加载设置](https://code.claude.com/docs/en/memory#agents-md)，也可能写入已有的 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md`。只选 Claude 时，通常用 `CLAUDE.md`。为了保留既有加载方式，有时会单独使用 `.claude/rules/shannon-thinking.md`。
- 个人全局通常用 `~/.codex/AGENTS.md` 和 `~/.claude/CLAUDE.md`。自定义过 `CODEX_HOME` 或 `CLAUDE_CONFIG_DIR` 时，先看预览的实际位置。全局目标必须在个人目录内。

要看完整句子，运行本页顶部的预览。安装器只管理 `<!-- shannon-thinking:start -->` 和 `<!-- shannon-thinking:end -->` 这一段。自己的规则放在标记外。组织策略、其他指令或未启用 Skill 的客户端可能影响触发。

## 遇到冲突怎么办

| 看到什么 | 先做什么 |
| --- | --- |
| 已有同名目录、链接或触发标记 | 先备份并确认是谁装的。手动安装的副本要手动管理。这个安装器装过的，回到原目录使用 `update` |
| 受管文件、链接或标记被改动 | 先将个人改动另存，再用原版包核对并恢复受管部分。重新预览。不要直接删安装记录或覆盖整个指令文件 |
| 安装记录找不到或路径不一致 | 核对当前目录、`--scope` 和两个自定义目录变量。换过生效的指令文件时，先预览原范围的卸载，再选择新位置重装 |
| 软链接创建失败 | 看输出是否已回退。核对现场后改选 `copy` |
| 出现 `install.lock` 或提示手动核对 | 先确认有没有另一个安装过程。若上次异常退出，备份目录和配置，对照记录与真实文件再处理。断电后不能保证自动恢复 |
| 看不到 Skill 或没有自动调用 | 先检查上表里的文件位置，重启客户端并点名。能点名却没有自动调用时，核对短指令和客户端设置。[自动触发有局限](overview.md#要不要添加短指令) |
