# Shannon Thinking

[English](../README.md) · 简体中文

Shannon Thinking 帮你和 **Codex**、**Claude Code** 一起解决复杂问题。告诉 Agent 你卡在哪里，它可以从其他领域找到结构相似的问题，解释哪些方法值得借用，再和你一起比较可行方案。

例如，五场工作坊的时间总是冲突，多租一间教室有用吗？[把排期问题转化成地图着色问题](#五场工作坊怎么排)，就能看出该调时间还是换讲者。

Skill 采用 Claude Shannon 在 1952 年的演讲 [Creative Thinking](../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) 中介绍的六种方法，包括简化、重述、泛化、分解、反演和类比。

## 安装

使用有权访问此私有仓库的 GitHub 账号登录，在 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 中选择以下一种安装包。

| 附件 | 用途 |
| --- | --- |
| `.tgz` | 使用 `npx` 交互式安装、更新和卸载。需要 Node.js 22.20.0 或更高版本及 npm。 |
| `.zip` | 手动安装。将 `shannon-thinking/` 解压到项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。 |

### 使用 npx 安装

将 `.tgz` 文件保存到下载目录。在 macOS 或 Linux 上，进入**目标项目的根目录**后执行以下命令。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.1.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

按提示输入选项编号，直接回车接受默认值。

1. **安装范围**　`1` 当前目录，`2` 个人全局。
2. **客户端**　`1` 两者，`2` Codex，`3` Claude Code。
3. **保存方式**　安装到两个客户端时，`1` 通过软链接共享一份文件，`2` 各存一份。
4. **短触发指令**　`1` 跳过，`2` 添加。添加后，Agent 遇到陌生任务或进展受阻时会收到使用该技能的提示。

核对预览中的文件路径，输入 `y` 确认安装。

## 使用方法

在项目中新建会话。在消息开头输入 `$shannon-thinking`（Codex）或 `/shannon-thinking`（Claude Code）即可指定使用。安装时添加了短触发指令，也可以直接描述问题，让 Agent 自行选择。

### 五场工作坊怎么排

```text
$shannon-thinking 我有 3 间教室、2 个时段，要安排 5 场工作坊。
每场占用一间教室和一整个时段。AB、BC、CD、DE、EA 各有一位共同讲者。
多租一间教室有用吗？请帮我找出冲突，比较几种调整办法。
```

**可以先省下租教室的钱。** 同一位讲者无法同时出席两场活动。借用地图着色的方法，把每场工作坊看成一块区域，共用讲者就算相邻，颜色代表时段。相邻区域需要不同的颜色。

假设 A 在第一时段，那么 B 得排到第二时段，接着 C 在第一、D 在第二、E 在第一。这样 E 和 A 就撞期了。把两个时段对调，冲突依旧存在。

| 可以调整的条件 | 时段一 | 时段二 | 时段三 |
| --- | --- | --- | --- |
| 保留全部讲者，增加一个时段 | A、C | B、D | E |
| 保留两个时段，找人代讲，解除 A 与 E 的冲突 | A、C、E | B、D | — |

日程有变化时，逐对检查共用讲者的场次是否错开，再数一数每个时段是否最多安排了三场。

## 用户指南

- [安装、更新与卸载](user/getting-started.md)
- [六种思维方法与应用示例](user/overview.md)
- [安装选项、文件路径与故障排查](user/configuration.md)
