# Shannon Thinking

[English](../README.md) · 简体中文

Shannon Thinking 是用于 **Codex** 和 **Claude Code** 的问题求解技能，适合在遇到陌生任务、约束冲突或常规方案反复失效时使用。

它引导 Agent 构造最小示例，尝试其他解法，再按原始要求验证结果。六种方法来自 Claude Shannon 在 1952 年的演讲 [Creative Thinking](../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)，分别为简化、重述、泛化、分解、反演和类比。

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

## 使用示例

安装后在项目中新建会话，按客户端选择下方的示例，排查日报漏单问题。

**Codex**

```text
$shannon-thinking 日报按“客户号:订单号”去重，但两列都可能含冒号。
请复现漏单，修复后验证每笔订单只保留第一次出现的记录，并维持原始顺序。
```

**Claude Code**

```text
/shannon-thinking 日报按“客户号:订单号”去重，但两列都可能含冒号。
请复现漏单，修复后验证每笔订单只保留第一次出现的记录，并维持原始顺序。
```

最小示例包含 `("c:a", "b")`、`("c", "a:b")` 和一条与第一笔完全相同的记录。前两笔订单拼接后都得到 `c:a:b`。正确的修复应按顺序保留前两笔，去掉重复记录。

## 用户指南

- [安装、更新与卸载](user/getting-started.md)
- [六种思维方法与应用示例](user/overview.md)
- [安装选项、文件路径与故障排查](user/configuration.md)
