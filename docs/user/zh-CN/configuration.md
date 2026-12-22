# 安装器配置与故障排查

[English](../en/configuration.md) · 简体中文 · [文档目录](../../README.zh-CN.md)

[预览安装](#安装预览) · [参数](#命令行参数) · [安装目录](#安装目录) · [提示词写入位置](#提示词写入哪个文件) · [故障排查](#故障排查)

## 安装预览

本页参数适用于 `.tgz` 中的项目安装器。使用 `npx skills add` 的用户请参阅[直接安装](getting-started.md#从-github-直接安装)和[更新与卸载](getting-started.md#更新与卸载)。

先按[安装指南](getting-started.md#使用项目安装器)把 `pkg` 设为本地 `.tgz` 文件的路径。在目标项目里运行以下命令，可以查看两个客户端共享一份 Skill 并写入提示词时，哪些文件会改变。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client both --mode symlink --trigger --dry-run
```

`--dry-run` 只显示计划。npx 可能更新自己的缓存。移除末尾的 `--dry-run` 后，安装器会在写入前请你确认。

如果只想为当前项目的 Codex 安装 Skill，并保留原有指令文件，请运行以下命令。

```sh
npx --yes --package="$pkg" shannon-thinking --scope project --client codex --no-trigger
```

## 命令行参数

安装器参数放在 `shannon-thinking` 后面。省略操作名时执行 `install`。交互终端会询问尚未指定的安装选项，使用 `--dry-run` 或安装器的 `--yes` 时，缺省选项取默认值。

| 参数 | 默认值 | 可选项与作用 |
| --- | --- | --- |
| `--scope` | `project` | `project` 以终端当前目录为根，`global` 以个人主目录为根。 |
| `--client` | `both` | `codex`、`claude` 或 `both`。 |
| `--mode` | 两个客户端用 `symlink`，单个用 `copy` | `symlink` 共享一份，`copy` 独立复制。单客户端只支持 `copy`。 |
| `--trigger`、`--no-trigger` | `--no-trigger` | 选择是否在客户端的指令文件中添加一段使用提示。 |
| `--dry-run` | 关闭 | 只看预览。 |
| `--yes` | 关闭 | 跳过安装器的交互选择和写入确认，与 `--dry-run` 互斥。 |
| `-h`、`--help` | — | 查看本地安装器的用法。 |
| `-v`、`--version` | — | 显示当前运行的安装包版本。 |

命令开头的 `npx --yes` 控制 npx 启动程序时的确认。只有写在 `shannon-thinking` 后的 `--yes` 才会让安装器直接执行。

[更新和卸载](getting-started.md#更新与卸载)沿用安装记录，只需指定范围和预览或确认选项。非交互环境中，先用 `--dry-run` 检查路径，再用安装器的 `--yes` 执行。

## 安装目录

| 客户端 | 当前项目 | 个人全局默认位置 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/shannon-thinking/` | `~/.agents/skills/shannon-thinking/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/shannon-thinking/` | `~/.claude/skills/shannon-thinking/` |
| 安装记录 | `.shannon-thinking/install.json` | `~/.shannon-thinking/install.json` |

**共享模式**将文件放在 Codex 目录。Claude Code 目录里放一个相对软链接，指向同一份文件。修改一处，两端都会读到新内容。迁移项目时请同时保留真实目录、软链接、安装记录和项目指令文件。

**复制模式**给每个客户端单独保存一份文件。安装器在更新时检查两个副本，任何一份含有手动改动时都会暂停。

## 提示词写入哪个文件

默认情况下，安装器保留原有指令文件。选择 `--trigger` 后，安装器会把[提示词原文](../../../installer/trigger.md)追加到预览列出的文件中。使用 `npx skills add` 或手动复制 Skill 后，也可以[自行粘贴提示词](getting-started.md#在-agentsmd-或-claudemd-中添加提示词可选)。

| 范围 | 安装器怎样选择文件 |
| --- | --- |
| 项目级 Codex | 优先使用非空的 `AGENTS.override.md`，否则使用 `AGENTS.md`。 |
| 项目级 Claude Code | 结合已有文件和[加载设置](https://code.claude.com/docs/en/memory#agents-md)选择 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md`。为保留既有加载顺序，有时会单独使用 `.claude/rules/shannon-thinking.md`。两个客户端能共用同一份指令时，只写一次。 |
| 个人全局 | Codex 默认在 `~/.codex/` 内按上述规则选择指令文件。Claude Code 默认使用 `~/.claude/CLAUDE.md`。 |

全局安装时，`CODEX_HOME` 改变 Codex 指令目录，Skill 仍放在 `~/.agents/skills/`。`CLAUDE_CONFIG_DIR` 改变 Claude Code 的全局 Skill 和指令目录。安装器要求这些目标位于个人主目录内。写入前请核对预览。

你可以在 `<!-- shannon-thinking:start -->` 和 `<!-- shannon-thinking:end -->` 两个标记之外添加自己的规则。安装器只维护两个标记及其间的提示，并记录自己补入的换行。

## 故障排查

| 现象 | 处理办法 |
| --- | --- |
| 新会话找不到 Skill | 核对当前项目、客户端和安装目录。检查 `SKILL.md` 是否直接位于 `shannon-thinking/` 下，软链接是否能打开。 |
| 能手动调用，Agent 没有主动使用 | 检查客户端实际加载的文件里是否有这段提示词，保存后新建会话。 |
| 同名目录、链接或触发标记已经存在 | 先备份并确认副本来源。有 `.shannon-thinking/install.json` 时用安装器更新。其他情况按原安装方式更新，参见 [Skills CLI](getting-started.md#通过-skills-cli-安装的-skill) 或[手动复制](getting-started.md#手动复制的-skill)。 |
| 文件、链接或指令段被改动 | 先另存手动修改，与原版安装包和记录对照。恢复安装器管理的部分后重新预览，个人规则保留在标记外。 |
| 找不到记录或路径与记录不符 | 核对当前目录、`--scope` 和两个客户端的配置目录。若改过设置，恢复安装时的路径后再预览。 |
| 系统无法创建软链接 | 核对失败后保留的文件，再用 `--mode copy` 重试。 |
| 提示 `install.lock` 已存在 | 先确认安装进程已经退出。若上次操作中断，备份现有文件和安装记录，参照原安装包与记录核对文件、软链接和提示词。处理完中断的写入后，再清理残留的 `.shannon-thinking/install.lock` 目录并重新预览。 |
