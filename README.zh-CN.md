# Shannon Thinking

[English](README.md) · 简体中文

Shannon Thinking 是一款面向 AI Agent 的 Skill，核心是克劳德·香农在 1952 年演讲[《Creative Thinking》](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)中介绍的六种思维方法。

其旨在借助 Agent 的跨领域知识，帮助用户抓住复杂问题的关键，发现不同问题背后的共同规律，找到原先未曾考虑的解决思路。

[安装与配置](#安装与配置) · [使用方法](#使用方法) · [文档](#文档)

## 安装与配置

Codex 和 Claude Code 都支持以下两种安装方式，任选一种即可。安装后可以直接[调用 Skill](#调用-skill)，也可以[添加提示词](#在-agentsmd-或-claudemd-中添加提示词可选)，提醒 Agent 何时主动使用它。

### 1. npx 安装

安装 Node.js 22.20.0 或更高版本、npm 和 Git 后，在项目根目录运行以下命令。无需登录 GitHub。

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

按提示选择客户端和安装范围，核对预览后确认安装。[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 会从公开仓库获取 Skill，保留原有的 `AGENTS.md` 和 `CLAUDE.md`。可以在命令末尾加上 `-a codex` 或 `-a claude-code` 指定客户端，加上 `-g` 安装到个人全局目录。

<details>
<summary>让安装器将提示词写入 AGENTS.md 或 CLAUDE.md</summary>

如需在首次安装时自动写入提示词，请改用项目安装器。从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `.tgz` 文件，保存到下载目录。在 macOS 或 Linux 上，从项目根目录运行以下命令。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

输入选项编号，或按回车接受默认值。

| 提示 | 选项 |
| --- | --- |
| 安装范围 | `1` 当前项目（默认） · `2` 个人全局 |
| 客户端 | `1` 两者（默认） · `2` Codex · `3` Claude Code |
| 双客户端保存方式 | `1` 通过软链接共享一份（默认） · `2` 各存一份 |
| 是否添加提示词 | `1` 跳过（默认） · `2` 添加 |

最后一项选 `2` 添加提示词。核对预览中的文件路径和提示词内容后，输入 `y` 安装。

</details>

### 2. 手动安装

从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `shannon-thinking-版本号.zip` 并解压。将整个 `shannon-thinking/` 文件夹复制到下表中的目标目录。项目路径相对于项目根目录。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

### 在 AGENTS.md 或 CLAUDE.md 中添加提示词（可选）

这段提示词会提醒 Agent 在遇到陌生问题、需要权衡多个条件或反复尝试无果时使用 Shannon Thinking。

按安装范围找到下表中的文件，将提示词追加到文件末尾。文件不存在时可以新建。若项目已有其他指令文件，请先[核对客户端读取的文件](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/zh-CN/configuration.md#提示词写入哪个文件)。安装器已写入提示词时，跳过这一步。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains,
open-ended research or design, tradeoffs across multiple constraints,
or alternative approaches. Reconsider it when attempts repeat, stall
or grow unwieldy. Skip routine tasks with a reliable path.
```

保存后新建会话。要取消提示，删除手动添加的这段文字即可。

## 使用方法

### 调用 Skill

在项目中新建会话，输入对应的命令和你想讨论的问题。如果已经交代过背景，可以直接引用前文。

| 客户端 | 输入示例 |
| --- | --- |
| Codex | `$shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |
| Claude Code | `/shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |

### 凯利公式案例

[凯利公式](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF)是一种资金管理方法，常用于确定[下注金额和股票仓位](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf)。这里的仓位指一笔交易投入的资金占总资金的比例。给定各种结果的概率和盈亏幅度，凯利公式可以算出使资金长期复利增长最快的仓位。

在股市里，这些数值恰恰最难估计。一笔交易有多大概率盈利？赚时能赚多少，亏时会亏多少？市场环境变了，过去的记录还能作为参考吗？

假设每笔交易的盈利和亏损幅度都已确定，剩下的难题就是如何估计一笔股票交易的胜率。

Agent 借助 Shannon Thinking 的六种方法，提出了几种估计胜率的思路。其中，泛化和反演还引出了一个新问题。

**如果胜率很难估准，能否让仓位的选择少依赖这个数值？**

| 思维方法 | 值得探索的方向 |
| --- | --- |
| 简化 | 只研究财报公布后买入的交易，事先定好止盈和止损价格。假设一定能按其中一个价格成交，预测整段股价走势就简化为判断哪个价格先到。 |
| 重述 | 先问哪些交易机会更有优势。按买入前的排名把历史交易分组，比较各组实际盈利的比例，看看排名能否帮助估计胜率。 |
| 泛化 | 用一组合理的胜率代替单一估计。比较不同仓位在最不利情形下的长期增长率，看看哪个方案更能承受估计误差。 |
| 分解 | 公司利润增长，股价为什么还会跌？分别研究实际利润、市场原先的预期，以及股价在财报公布前已经反映了多少好消息。 |
| 反演 | 先选定一个仓位，再根据盈亏幅度反推资金长期增长所需的最低胜率。再看现有证据是否足以判断胜率高于这条分界线。 |
| 类比 | 天气预报员会把预报降雨概率相近的日子放在一起，统计实际下雨的比例。用同样的办法回看交易记录，可以发现模型在哪些情况下高估了胜率。 |

如果你对“先排序，再估计胜率”感兴趣，可以请 Agent 继续调查。

> 学术界怎样给交易机会排序？投资机构如何使用排名？哪些方法还能把排名换算成盈利概率？如果我只有历史价格和财报，哪些方法可行，还缺哪些数据？请附上论文、技术文档或公开实现。

[完整案例](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/zh-CN/overview.md#从六种方法到四条研究路线)展示了如何组合这六种方法，形成四条研究路线。

## 文档

- [文档目录](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)
- [安装、更新与卸载](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/zh-CN/getting-started.md)
- [使用指南与完整案例](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/zh-CN/overview.md)
- [安装器配置与故障排查](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/zh-CN/configuration.md)
