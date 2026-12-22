# Shannon Thinking

[English](../README.md) · 简体中文

Shannon Thinking 是一款面向 AI Agent 的 Skill，核心是克劳德·香农在 1952 年演讲[《Creative Thinking》](../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)中介绍的六种思维方法。

其旨在借助 Agent 的跨领域知识，帮助用户抓住复杂问题的关键，发现不同问题背后的共同规律，找到原先未曾考虑的解决思路。

[安装](#安装) · [添加提示词](#在-agentsmd-或-claudemd-中添加提示词可选) · [使用方法](#使用方法) · [使用示例](#使用示例--用凯利公式管理股票仓位) · [文档](#文档)

## 安装

### 1. npx 安装

安装 Node.js 22.20.0 或更高版本、npm 和 Git 后，在项目根目录运行以下命令。私有仓库需要 Git 读取权限。

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 会直接从仓库安装 `shannon-thinking`，保留现有的 `AGENTS.md` 和 `CLAUDE.md`。要指定客户端，在命令末尾加上 `-a codex` 或 `-a claude-code`。要在所有项目中使用，再加上 `-g`。

安装后可[手动将提示词添加到 `AGENTS.md` 或 `CLAUDE.md`](#在-agentsmd-或-claudemd-中添加提示词可选)。

<details>
<summary>让安装器把提示词写入 AGENTS.md 或 CLAUDE.md（可选）</summary>

首次安装时，可以改用项目安装器，将[下方的提示词](#在-agentsmd-或-claudemd-中添加提示词可选)追加到 Agent 的指令文件。默认跳过这一步。

从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `.tgz` 到下载目录，在项目根目录运行以下命令（macOS 或 Linux）。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

选好安装范围和客户端后，最后一项选 `2` 添加提示词，或按回车跳过。预览会列出将要修改的文件和提示词全文。输入 `y` 确认后，安装器才会写入。

</details>

### 2. 手动安装

从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载 `shannon-thinking-版本号.zip`。解压后，将整个 `shannon-thinking/` 文件夹复制到下表中的目标目录。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

安装后可[手动将提示词添加到 `AGENTS.md` 或 `CLAUDE.md`](#在-agentsmd-或-claudemd-中添加提示词可选)。

## 在 AGENTS.md 或 CLAUDE.md 中添加提示词（可选）

用 npx 安装或手动复制 Skill 后，都可以添加同一段提示词，提醒 Agent 在遇到陌生问题、需要权衡多个条件或反复尝试无果时使用 `shannon-thinking`。

按安装范围选择文件。项目文件位于项目根目录，全局文件的默认路径见下表。

| 客户端 | 当前项目 | 个人全局 |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

将下面的提示词追加到文件末尾。文件不存在时可以新建。安装器已写入这段提示词时，跳过这一步。

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains, open-ended research or design, tradeoffs across multiple constraints, or alternative approaches.
Reconsider it when attempts repeat, stall or grow unwieldy.
Skip routine tasks with a reliable path.
```

保存后新建会话。要取消提示，删除自己添加的这段文字即可。

## 使用方法

在项目中新建会话，使用对应客户端的命令。已经讨论过的问题也可以直接引用前文。

| 客户端 | 示例 |
| --- | --- |
| Codex | `$shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |
| Claude Code | `/shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |

## 使用示例 · 用凯利公式管理股票仓位

[凯利公式](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF)是一种资金管理方法。它根据各种结果的概率和盈亏幅度，计算每次投入多大比例的本金能让资金的长期复利增长最快。它常用于确定[下注金额和股票交易的仓位](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf)。这里的仓位指一笔交易投入的资金占总资金的比例。

在股市中，公式所需的信息恰恰最难获得。一笔交易有多大概率盈利？盈利和亏损的幅度各有多大？市场环境变化后，过去的经验还适用吗？

即使先假设每次盈利和亏损的幅度都固定下来，仍有一个难题。

**如何准确估计一笔股票交易的胜率？**

### 六种思维方法如何帮助我们应对胜率的不确定性

围绕这个问题，Agent 运用 Shannon Thinking 的六种方法，既提出了改进胜率估计的办法，也考虑了如何减少交易决策对精确胜率的依赖。

| 思维方法 | 可以怎样入手 |
| --- | --- |
| 简化 | 只研究一类交易，例如财报公布后买入。事先定好盈利卖出和亏损退出的价格。假设每笔交易都能在其中一个价位成交，预测整段股价走势就简化为判断哪个价位先到。 |
| 重述 | 也许很难说出每笔交易的胜率，但可以先判断哪些机会更有优势。把过去的交易按买入前的排名分组，分别统计排名靠前、居中和靠后的交易有多少最终盈利。 |
| 泛化 | 从一个确定的胜率扩展到一组合理的估计。如果实际胜率落在这个范围的最低端，原先看好的仓位还合适吗？也可以按这种悲观情形下的长期增长率重新选择仓位。 |
| 分解 | 公司利润增长，股价为什么还会跌？把业绩和股价反应分开研究。市场原本预期公司赚多少？实际利润是否超出预期？好消息是否早已反映在股价里？ |
| 反演 | 先选定一个仓位。按预期的盈亏幅度，胜率要超过多少，资金才有望长期增长？有了这条分界线，就知道哪些信息可能改变决定。 |
| 类比 | 天气预报员可以回看过去预报降雨概率相近的日子，统计实际下雨的比例。交易预测也可以这样分组，看看模型在哪些情况下经常过于乐观。 |

### 后续提问 · 投资机构如何使用排名？

假设你对“先排序，再估计胜率”感兴趣，可以接着请 Agent 查找资料。

> 请查一查学术界怎样给交易机会排序，投资机构或量化平台在实际工作中怎样使用排名。哪些做法还会把排名换算成盈利概率？如果我手上只有历史价格和财报，哪些做法可行，还缺哪些数据？请给出原始资料和判断依据。

[使用指南](user/overview.md#从六种方法到四条研究路线)进一步介绍了这些方法如何组合，以及每条路线适合解决什么问题。

## 文档

- [安装、更新与卸载](user/getting-started.md)
- [使用指南与完整案例](user/overview.md)
- [安装器配置与故障排查](user/configuration.md)
