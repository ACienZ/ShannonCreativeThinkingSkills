# 安装与维护

本指南适用于 Codex 和 Claude Code。项目级安装仅针对当前目录及客户端识别的项目范围。用户级安装供当前用户在多个项目中使用。

## 安装方式与环境要求

从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载对应版本。私有仓库要求账号具有访问权限。

| 文件 | 用途 | 环境要求 |
| --- | --- | --- |
| `shannon-thinking-版本号.tgz` | [交互式安装](#使用-npx-安装)、更新、卸载 | Node.js ≥ 22.20.0、npm 和 npx。首次运行可能需要联网获取依赖 |
| `shannon-thinking-版本号.zip` | [手动安装](#手动安装)独立 Skill | 能解压 ZIP 和复制目录 |
| `SHA256SUMS` | 验证两个安装包的完整性 | 可计算 SHA-256 的工具 |

GitHub 自动生成的 Source code 归档包含整个仓库。下文命令使用发行附件，适用于 macOS 和 Linux。

### 检查下载是否完整

将同一版本的两个压缩包与 `SHA256SUMS` 放在同一目录。进入该目录执行以下命令，两个文件均应显示 `OK`。若校验失败，请重新核对版本和下载内容。

```sh
shasum -a 256 -c SHA256SUMS
```

## 使用 npx 安装

在目标项目的根目录打开终端，设置安装包的实际路径。保留 `.tgz` 文件，无需解压。

<!-- x-release-please-start-version -->
```sh
pkg="$HOME/Downloads/shannon-thinking-0.1.0.tgz"
npx --yes --package="$pkg" shannon-thinking
```
<!-- x-release-please-end -->

[npx](https://docs.npmjs.com/cli/v11/commands/npx/) 运行本地安装包中的程序。命令开头的 `--yes` 允许 npx 准备程序，安装器仍会在写入前单独确认。后续示例复用 `pkg`，更换终端后需要重新设置。

| 提示 | 选择方法 |
| --- | --- |
| 安装范围 | 选择“当前目录”或“个人全局”。项目级安装使用终端当前目录。 |
| 客户端 | 选择“两者”、Codex 或 Claude Code。 |
| 保存方式 | 仅在双客户端时询问。默认共享同一份文件，不能使用软链接时选“各存一份”。 |
| 短触发指令 | 默认跳过。选择“添加”后，安装器会在预览中列出需要修改的指令文件。 |
| 写入确认 | 核对路径和文件列表，输入 `y` 确认。直接回车取消，也可以在任一步输入 `q` 退出。 |

[配置参考](configuration.md)列出了对应参数、默认值、目录和预览方法。

## 手动安装

解压独立 ZIP，或从源码取出 [shannon-thinking 目录](../../skills/shannon-thinking/)。将该目录完整复制到[客户端的目标位置](configuration.md#安装目录)，保留 `SKILL.md` 和同级的 `references/`。如有同名目录，请先备份并比较内容。

例如，手动安装到当前项目的 Codex 后，入口路径为 `.agents/skills/shannon-thinking/SKILL.md`。手动复制不会写入触发指令或安装记录，后续更新和删除也由使用者自行管理。

## 安装验证

新建客户端会话，选择对应命令。安装在项目内时，请从该项目启动客户端。

| 客户端 | 验证消息 |
| --- | --- |
| Codex | `$shannon-thinking 请读取 SKILL.md，列出四档探索深度。` |
| Claude Code | `/shannon-thinking 请读取 SKILL.md，列出四档探索深度。` |

核对工具记录中的调用或入口读取事件，并检查回复是否列出 Direct、Quick scan、Structured exploration 和 Deep exploration。仅凭回复无法确认文件来源。若无法调用，参见[故障排查](configuration.md#故障排查)。

## 更新与卸载

以下命令适用于安装器管理的副本。项目级操作需在原目录执行。用户级操作将 `project` 换为 `global`。可先在命令末尾追加 `--dry-run` 预览。

**更新**前将 `pkg` 改为新版 `.tgz` 的路径。更新沿用已记录的客户端、保存方式和触发选项。

```sh
npx --yes --package="$pkg" shannon-thinking update --scope project
```

**卸载**时保留 `.shannon-thinking/install.json` 供安装器核对。需要更换客户端或保存方式时，先卸载再按新选项安装。

```sh
npx --yes --package="$pkg" shannon-thinking uninstall --scope project
```

## 从本仓库打包

已检出源码的用户可在 **ShannonCreativeThinkingSkills 仓库根目录**运行 [npm pack](https://docs.npmjs.com/cli/v11/commands/npm-pack/)。确保下载目录已存在。

```sh
npm pack --ignore-scripts --pack-destination "$HOME/Downloads"
```

将 `pkg` 指向生成的文件。切换到**目标项目根目录**后，按[交互式安装步骤](#使用-npx-安装)操作。
