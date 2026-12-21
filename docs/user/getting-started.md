# 第一次安装 Shannon Thinking

**只想在一个项目里试一下**，选“当前目录”。以后不同项目都要用，再考虑装到“个人全局”。只想复制四个文件，可以跳到[手动安装](#手动安装)。

## 1. 拿到安装器

下面的命令适用于 macOS 和 Linux 的终端。先运行 `node --version`，需要 Node.js 22.20.0 或更高版本，以及 npm 和 npx。首次执行 npx 可能需要联网获取依赖。

打开[仓库发行页](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases)，在对应版本的 Assets 中找 `shannon-thinking-版本号.tgz`，保存到下载目录，不用解压。私有仓库需要访问权限。不要选 GitHub 自动生成的 Source code。拿到 `.tgz` 后可以直接去第 2 步。

### 检查下载是否完整

想检查下载，可以把同一版本的 `.tgz`、`.zip` 和 `SHA256SUMS` 放进同一个目录。在该目录的终端执行下面的命令。两个压缩包都应当显示 `OK`。若校验失败，先不要安装，重新核对文件名与版本。

```sh
shasum -a 256 -c SHA256SUMS
```

### 从本仓库打包

还没有发行包时，在 **ShannonCreativeThinkingSkills 仓库根目录**运行下面的命令。确保下载目录已经存在。记下最后一行打印的文件名。

```sh
npm pack --ignore-scripts --pack-destination "$HOME/Downloads"
```

[npm pack](https://docs.npmjs.com/cli/v11/commands/npm-pack/) 把安装器和这一版 Skill 装在同一个文件里。[npx](https://docs.npmjs.com/cli/v11/commands/npx/) 负责运行这个文件里的安装器。你不用把安装器装成全局命令。

## 2. 在自己的项目里运行

切到**你要使用 Skill 的项目根目录**，在那里打开终端。把第一行换成实际文件路径。后面的命令会复用第一行设置的 `pkg`，换终端后要再设一次。

<!-- x-release-please-start-version -->
```sh
pkg="$HOME/Downloads/shannon-thinking-0.1.0.tgz"
npx --yes --package="$pkg" shannon-thinking
```
<!-- x-release-please-end -->

这条命令里的 `--yes` 同意 npx 准备程序。安装器还会单独问你能不能写文件。

1. 选 **当前目录**。预览中的绝对路径应当是你的目标项目。
2. 选 **两者**、**Codex** 或 **Claude Code**。只选一个就跳过下一项。
3. 选 **共享一份**，两个客户端打开的是同一份文件。若电脑不能创建软链接，选 **各存一份**。
4. 想要自动提醒就选 **添加**。想先点名体验就选 **跳过**，已有指令文件不会改变。
5. 看完清单，输入 `y` 才安装。确认时直接回车会取消。前面任一步也可以输入 `q` 退出。

## 3. 验证装好了没有

重开客户端，在刚才的项目里新建会话。按你使用的客户端发送一句。

| 客户端 | 直接发给 Agent 的消息 |
| --- | --- |
| Codex | `$shannon-thinking 请查看入口文档，告诉我四档探索深度叫什么。` |
| Claude Code | `/shannon-thinking 请查看入口文档，告诉我四档探索深度叫什么。` |

入口里的四档是 Direct、Quick scan、Structured exploration 和 Deep exploration。对照[目录表](configuration.md#文件放在哪里)打开 `SKILL.md`，确认文件位置是否正确。能答出四档只是一次快速检查，想看它解决实际问题，接着试[日报漏行](overview.md#日报为什么少了一行)。

## 更新或卸载

回到安装时选的目录。更新前，先把 `pkg` 改成**新版**压缩包的完整路径。安装器只使用指定包里的版本。以下两条命令任选其一，都会先给你看计划。

```sh
npx --yes --package="$pkg" shannon-thinking update --scope project
```

```sh
npx --yes --package="$pkg" shannon-thinking uninstall --scope project
```

个人全局安装把 `project` 换成 `global`。只想看计划就追加 `--dry-run`。更新会沿用原来的客户端、共享方式和短指令选择。要改这些选择，先卸载再装。别删 `.shannon-thinking/install.json`，它用来识别哪些内容归安装器管理。遇到冲突，先看[如何保住自己的改动](configuration.md#遇到冲突怎么办)。

## 手动安装

取出仓库的 [shannon-thinking 文件夹](../../skills/shannon-thinking/)，或解压发行页提供的独立 Skill ZIP。把整个 `shannon-thinking` 文件夹放到[目标目录](configuration.md#文件放在哪里)。已经有同名文件夹时先备份并比对。不能漏掉 `references/`，也不要多套一层同名目录。

接着做上面的第 3 步。手动复制不会添加短指令，也没有安装记录。更新时自行备份和替换这四个文件，卸载时只移除自己放进去的内容。
