# Shannon Thinking

**Shannon Thinking** 是用于 Codex 和 Claude Code 的问题求解技能。面对陌生工具、相互冲突的约束或反复失败的方案时，它引导 Agent 找出需要验证的假设，尝试另一种解法，并按原始要求检查结果。

它采用 Claude Shannon 在 1952 年演讲 [Creative Thinking](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) 中介绍的六种方法。探索深度、工具调用和失败恢复流程是针对 AI Agent 的扩展。

## 安装

从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 下载发行附件。访问私有仓库需要相应权限。

| 方式 | 下载文件 | 适用场景 |
| --- | --- | --- |
| **交互式安装** | `.tgz` | 选择客户端、项目级或用户级安装，按需添加触发指令，支持更新和卸载 |
| [手动安装](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md#手动安装) | `.zip` | 直接复制独立 Skill，无需 Node.js |

### 使用 npx 安装

需要 Node.js 22.20.0 或更高版本及 npm。将 `.tgz` 保存到下载目录，在**目标项目根目录**执行以下命令。示例适用于 macOS 和 Linux。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.1.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

默认安装到当前项目。选择客户端后，核对文件路径并输入 `y` 确认。要在多个项目中使用，安装范围选择“个人全局”。本项目尚未发布到公共 npm。

## 使用示例

安装后新建会话。下面两条消息描述同一个调试任务，按客户端选择一条。

**Codex**

```text
$shannon-thinking 日报按“客户号:订单号”去重，两列都可能含冒号。请复现漏行，修复后验证去重和顺序。
```

**Claude Code**

```text
/shannon-thinking 日报按“客户号:订单号”去重，两列都可能含冒号。请复现漏行，修复后验证去重和顺序。
```

`("c:a", "b")` 和 `("c", "a:b")` 拼接后都是 `c:a:b`。可用这两条记录和一条完全重复的记录验证修复。正确结果保留两笔不同订单，并维持首次出现的顺序。

也可以在安装时添加短触发指令，让 Agent 在任务复杂或进展受阻时考虑调用 Skill。是否自动调用取决于具体任务和客户端。

## 文档

- [安装、验证、更新与卸载](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [六种思维方法与应用示例](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [安装选项、文件路径与故障排查](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
- [项目文档与测试报告](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.md)
