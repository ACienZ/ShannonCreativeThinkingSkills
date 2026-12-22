# 安装器配置与故障排查

下文假定已按[安装指南](getting-started.md#使用-npx-安装)将 `pkg` 设为本地 `.tgz` 的路径。参数写在 `shannon-thinking` 后面。

## 安装预览

以下命令预览当前项目的双客户端安装，启用共享目录和触发指令。预览不写入项目或用户配置，npx 仍可能更新自身缓存。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client both --mode symlink --trigger --dry-run
```

移除末尾的 `--dry-run` 可进入安装确认。若只需项目级 Codex 副本，且希望保留现有指令文件，使用以下命令。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client codex --no-trigger
```

## 参数

在交互终端中，安装器会询问未指定的安装选项。使用 `--dry-run` 或安装器的 `--yes` 时，未指定的选项取默认值。

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `--scope project\|global` | `project` | 当前工作目录或当前用户的个人目录 |
| `--client both\|codex\|claude` | `both` | 同时安装两个客户端，或指定其中之一 |
| `--mode symlink\|copy` | 双客户端 `symlink`，单客户端 `copy` | 双客户端可共享或独立复制。单客户端只能复制 |
| `--trigger`、`--no-trigger` | `--no-trigger` | 是否在客户端指令文件中添加短触发指令 |
| `--dry-run` | 关闭 | 仅预览，不进入交互确认 |
| `--yes` | 关闭 | 跳过安装器确认，不能与 `--dry-run` 同用 |
| `--help`、`--version` | — | 显示帮助或版本并退出 |

[更新与卸载](getting-started.md#更新与卸载)只接受范围、预览和确认选项。命令开头的 `npx --yes` 与安装器参数 `shannon-thinking --yes` 分别控制两个程序。

## 安装目录

| 客户端 | 项目级 | 用户级 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/shannon-thinking/` | `~/.agents/skills/shannon-thinking/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/shannon-thinking/` | `~/.claude/skills/shannon-thinking/` |

**共享模式**下，文件存在 Codex 目录，Claude Code 通过相对软链接访问同一份文件。修改任一入口的内容都会影响另一端。单独复制软链接可能导致目标丢失。**复制模式**下，每个客户端有独立副本。

安装器在安装范围的根目录创建 `.shannon-thinking/install.json`，记录版本、安装选项和受管文件。共享项目安装时应一并保留真实目录、相对链接、安装记录和选用的项目指令，不要提交个人配置。

## 短触发指令

- **项目级 Codex** 优先使用非空的 `AGENTS.override.md`，否则使用 `AGENTS.md`。
- **项目级 Claude Code** 根据[加载配置](https://code.claude.com/docs/en/memory#agents-md)及现有文件选择 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md`。必要时使用 `.claude/rules/shannon-thinking.md`，避免影响已有规则。双客户端可共用指令时只写一份。
- **用户级** 默认使用 `~/.codex/AGENTS.md` 和 `~/.claude/CLAUDE.md`。已设置 `CODEX_HOME` 或 `CLAUDE_CONFIG_DIR` 时，以安装预览为准。用户级目标需位于个人目录内。

[触发指令原文](../../installer/trigger.md)位于 `<!-- shannon-thinking:start -->` 与 `<!-- shannon-thinking:end -->` 标记之间。自定义规则应写在标记以外。安装器只维护标记内的指令和安装时补入的换行。

## 故障排查

| 现象 | 处理方法 |
| --- | --- |
| 已有同名目录、链接或触发标记 | 先备份，区分手动安装和安装器管理的副本。后者应在原范围使用 `update`。 |
| 受管文件、软链接或指令被修改 | 另存修改，用原版包比对受管内容后重新预览。保留其他指令和安装记录。 |
| 未找到安装记录，或记录与路径不符 | 检查工作目录、`--scope` 和自定义目录变量。变更指令位置前，先在原范围预览卸载。 |
| 软链接创建失败 | 确认回退结果，核对原有文件后改用 `copy`。 |
| 存在 `install.lock` 或要求手动核对 | 确认没有正在运行的安装器。备份现场，对照安装记录检查中断的写入。 |
| 找不到 Skill 或未自动调用 | 检查目录并新建会话，尝试显式调用。如果可以调用，检查短指令和客户端规则。详见[自动触发的限制](overview.md#自动触发的限制)。 |
