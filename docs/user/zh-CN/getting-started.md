# 安装、更新与卸载

[English](../en/getting-started.md) · 简体中文 · [文档目录](../../README.zh-CN.md)

[安装与配置](#安装与配置) · [首次使用](#首次使用) · [更新与卸载](#更新与卸载) · [安装包](#安装包)

## 安装与配置

使用 Codex 或 Claude Code 时，可以通过 npx 安装，也可以手动复制 Skill。项目安装只对当前项目生效，个人全局安装可跨项目使用。两种方式都支持[手动添加提示词](#在-agentsmd-或-claudemd-中添加提示词可选)。

### 1. npx 安装

需要 Node.js 22.20.0 或更高版本、npm 和 npx。选择下面的一种方式即可。

#### 从 GitHub 直接安装

仓库已公开，无需登录 GitHub。安装 Git 后，在项目根目录的交互式终端中运行以下命令。

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 从 `main` 分支读取 `skills/shannon-thinking/`。按提示选择客户端、安装范围和保存方式，确认预览中列出的目标目录后再安装。也可以在命令末尾添加参数。

| 目标 | 追加参数 |
| --- | --- |
| 当前项目的 Codex | `-a codex` |
| 当前项目的 Claude Code | `-a claude-code` |
| 当前项目的两个客户端 | `-a codex claude-code` |
| 所有项目的两个客户端 | `-g -a codex claude-code` |

在脚本或没有交互终端的环境中，请指定客户端并加上 `-y`。例如，以下命令会在当前项目中为 Codex 和 Claude Code 安装 Skill，跳过 npx 和 Skills CLI 的确认提示。

```sh
npx --yes skills add ACienZ/ShannonCreativeThinkingSkills -a codex claude-code -y
```

项目安装会在 `skills-lock.json` 中记录来源和提交版本。`AGENTS.md` 和 `CLAUDE.md` 保持原样。

#### 使用项目安装器

如果要安装指定版本，或希望安装器代为添加提示词，请使用发布包。已通过 `npx skills add` 安装的用户可以直接[手动添加提示词](#在-agentsmd-或-claudemd-中添加提示词可选)。

1. 从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `shannon-thinking-版本号.tgz`，保存到下载目录，保留压缩格式。
2. 在项目根目录打开终端。下面以 macOS 和 Linux 为例。
3. 运行以下命令。如果下载位置不同，将第一行改为实际路径。

<!-- x-release-please-start-version -->
```sh
pkg="$HOME/Downloads/shannon-thinking-0.2.0.tgz"
npx --yes --package="$pkg" shannon-thinking
```
<!-- x-release-please-end -->

[`npx --yes`](https://docs.npmjs.com/cli/v11/commands/npx/) 允许 npx 准备并启动安装程序。安装器还会单独列出要修改的文件，请在预览后确认。

| 提示 | 按回车时的默认选择 | 什么时候改选 |
| --- | --- | --- |
| 安装范围 | `1` 当前目录 | 想在多个项目使用时选 `2` 个人全局。 |
| 客户端 | `1` 两者 | 只用 Codex 选 `2`，只用 Claude Code 选 `3`。 |
| 保存方式 | `1` 共享一份 | 两个客户端需要独立副本，或系统无法创建软链接时选 `2`。单客户端自动复制。 |
| 是否写入提示词 | `1` 跳过 | 选 `2` 将提示词追加到预览列出的文件，保留原有内容。 |

确认预览中的安装范围、Skill 目录和指令文件。输入 `y` 写入，直接回车取消。也可以在任一提示处输入 `q` 退出。

安装器在选定范围内保存 `.shannon-thinking/install.json`。更新和卸载都要用到这份记录，请一并保留。[配置参考](configuration.md)列出了所有参数和文件位置。

### 2. 手动安装

1. 从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `shannon-thinking-版本号.zip` 并解压，或直接打开仓库的 [Skill 目录](../../../skills/shannon-thinking/)。
2. 按客户端和安装范围选择下表中的目录。目录不存在时可以新建。
3. 把整个 `shannon-thinking/` 文件夹复制进去。已有同名目录时，先备份个人改动。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

以当前项目的 Codex 为例，复制后应能看到以下文件。

```text
.agents/skills/shannon-thinking/
├── SKILL.md
└── references/
    ├── methods.md
    ├── cases.md
    └── claude-shannon-creative-thinking-1952.pdf
```

### 在 AGENTS.md 或 CLAUDE.md 中添加提示词（可选）

这段提示词会提醒 Agent 在任务陌生、约束冲突或反复受阻时使用 Shannon Thinking。若安装器已添加提示词，直接进入[首次使用](#首次使用)。

按安装范围找到对应文件。项目路径相对于项目根目录。如果使用 `AGENTS.override.md`、`.claude/CLAUDE.md` 或自定义配置目录，请先[核对客户端读取的文件](configuration.md#提示词写入哪个文件)。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

将下面的提示词追加到文件末尾，保存后新建会话。文件不存在时可以新建。

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains,
open-ended research or design, tradeoffs across multiple constraints,
or alternative approaches. Reconsider it when attempts repeat, stall
or grow unwieldy. Skip routine tasks with a reliable path.
```

## 首次使用

在项目的新会话中输入对应的命令，试着让 Agent 分析一个你关心的问题。

| 客户端 | 输入示例 |
| --- | --- |
| Codex | `$shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |
| Claude Code | `/shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |

可以在客户端的 Skill 列表或调用记录里确认 `shannon-thinking` 已加载。找不到时请参考[故障排查](configuration.md#故障排查)。[使用指南](overview.md)展示了如何根据回答继续提问。

## 更新与卸载

按最初的安装方式选择操作。若手动追加过提示词，卸载时请一并删除自己添加的段落，保留文件里的其他内容。

### 通过 Skills CLI 安装的 Skill

如果最初运行的是 `npx skills add`，请在原项目根目录使用下表中的命令。全局安装使用右侧一列。

| 操作 | 当前项目 | 个人全局 |
| --- | --- | --- |
| 更新 | `npx skills update shannon-thinking -p` | `npx skills update shannon-thinking -g` |
| 卸载 | `npx skills remove shannon-thinking` | `npx skills remove shannon-thinking -g` |

### 通过项目安装器安装的 Skill

回到当初安装的项目目录。个人全局安装请将 `project` 改为 `global`。新开终端后，先按[安装步骤](#使用项目安装器)重新设置 `pkg`。

#### 更新到新版本

下载新版 `.tgz`，将 `pkg` 指向新文件。先预览，再执行更新。

```sh
npx --yes --package="$pkg" shannon-thinking update --scope project --dry-run
npx --yes --package="$pkg" shannon-thinking update --scope project
```

更新沿用原来的客户端、保存方式和是否写入提示词的选择。若要更换这些选项，先卸载原副本，再按新选项安装。

#### 卸载

```sh
npx --yes --package="$pkg" shannon-thinking uninstall --scope project --dry-run
npx --yes --package="$pkg" shannon-thinking uninstall --scope project
```

检查预览后确认。安装器会移除安装记录中列出的 Skill 文件、软链接和它添加的指令段，保留你在指令段以外写的内容。若提示文件被修改，按[冲突处理说明](configuration.md#故障排查)保留个人改动。

### 手动复制的 Skill

- **更新**　备份个人改动，解压新版 ZIP，用其中的 `shannon-thinking/` 替换原目录。
- **卸载**　从[安装目录](#2-手动安装)移除手动复制的 `shannon-thinking/`，保留同级的其他 Skill。

## 安装包

### 发布附件与校验

打开[最新版本](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest)的 **Assets**，按用途下载对应文件。发布附件可直接下载，无需登录 GitHub。

| 文件 | 用途 |
| --- | --- |
| `shannon-thinking-版本号.tgz` | 通过 npx 运行项目安装器。可以预览文件变更、追加提示词，之后还能用安装器更新和卸载。 |
| `shannon-thinking-版本号.zip` | 手动复制独立 Skill。无需 Node.js。 |
| `SHA256SUMS` | 可选。用于核对同一版本的两个安装包。 |

GitHub 另列的 **Source code** 包含整个源码仓库。

<details>
<summary>如何校验下载的文件</summary>

将同一版本的两个安装包与 `SHA256SUMS` 放在同一个目录，在该目录运行以下命令。两行结果都应为 `OK`。

```sh
shasum -a 256 -c SHA256SUMS
```

</details>

### 从源码制作安装包

已检出仓库时，可在仓库根目录用 [npm pack](https://docs.npmjs.com/cli/v11/commands/npm-pack/) 生成 `.tgz`。先确认下载目录已存在。

```sh
npm pack --ignore-scripts --pack-destination "$HOME/Downloads"
```

记下生成的文件名，切换到目标项目的根目录，再按[项目安装器的说明](#使用项目安装器)操作。
