# Shannon Thinking

[English](../README.md) · 简体中文

Shannon Thinking 是一款面向 AI Agent 的 Skill，核心是克劳德·香农在 1952 年演讲[《Creative Thinking》](../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf)中介绍的六种思维方法。

面对复杂问题，Agent 可以帮你理清关键条件，换一种更容易求解的问法，再把目标拆成可以逐步完成的任务。遇到陌生难题，它还可以从个案中找出普遍规律，借用其他领域的解法，或从期望的结果倒推需要满足的条件。

[安装](#安装) · [使用指南](user/overview.md) · [配置与排障](user/configuration.md)

## 凯利公式在股市中的应用

[凯利公式](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF)是一种资金管理方法。它根据各种结果的概率和盈亏幅度，计算每次投入多大比例的本金能让资金的长期复利增长最快。它常用于确定[下注金额和股票交易的仓位](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf)。这里的仓位指一笔交易投入的资金占总资金的比例。

在股市中，公式所需的信息恰恰最难获得。一笔交易有多大概率盈利？盈利和亏损的幅度各有多大？市场环境变化后，过去的经验还适用吗？

即使先假设每次盈利和亏损的幅度都固定下来，仍有一个难题。

**如何准确估计一笔股票交易的胜率？**

### Agent 提出的六个探索方向

围绕这个问题，Agent 运用 Shannon Thinking 的六种方法，既提出了改进胜率估计的办法，也考虑了如何减少交易决策对精确胜率的依赖。

| 思维方法 | 可以怎样入手 |
| --- | --- |
| 简化 | 只研究一类交易，例如财报公布后买入。事先定好盈利卖出和亏损退出的价格。假设每笔交易都能在其中一个价位成交，预测整段股价走势就简化为判断哪个价位先到。 |
| 重述 | 也许很难说出每笔交易的胜率，但可以先判断哪些机会更有优势。把过去的交易按买入前的排名分组，分别统计排名靠前、居中和靠后的交易有多少最终盈利。 |
| 泛化 | 从一个确定的胜率扩展到一组合理的估计。如果实际胜率落在这个范围的最低端，原先看好的仓位还合适吗？也可以按这种悲观情形下的长期增长率重新选择仓位。 |
| 分解 | 公司利润增长，股价为什么还会跌？把业绩和股价反应分开研究。市场原本预期公司赚多少？实际利润是否超出预期？好消息是否早已反映在股价里？ |
| 反演 | 先选定一个仓位。按预期的盈亏幅度，胜率要超过多少，资金才有望长期增长？有了这条分界线，就知道哪些信息可能改变决定。 |
| 类比 | 天气预报员可以回看过去预报降雨概率相近的日子，统计实际下雨的比例。交易预测也可以这样分组，看看模型在哪些情况下经常过于乐观。 |

### 选一个方向继续追问

假设你对“先排序，再估计胜率”感兴趣，可以接着请 Agent 查找资料。

> 请查一查学术界怎样给交易机会排序，投资机构或量化平台在实际工作中怎样使用排名。哪些做法还会把排名换算成盈利概率？如果我手上只有历史价格和财报，哪些做法可行，还缺哪些数据？请给出原始资料和判断依据。

[使用指南](user/overview.md#从六种方法到四条研究路线)进一步介绍了这些方法如何组合，以及每条路线适合解决什么问题。

## 安装

安装器支持 **Codex** 和 **Claude Code**。使用有权访问此仓库的 GitHub 账号登录，从 [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) 的 **Assets** 下载所需文件。

| 方式 | 下载文件 | 适用场景 |
| --- | --- | --- |
| 交互式安装 | `.tgz` | 选择客户端和安装范围，后续可用同一工具更新或卸载。需要 Node.js 22.20.0 或更高版本、npm 和 npx。 |
| 手动安装 | `.zip` | 直接复制独立 Skill。将解压后的 `shannon-thinking/` 放入项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。 |

### 使用 npx 安装

在 macOS 或 Linux 上，将 `.tgz` 保存到下载目录，进入**要使用 Skill 的项目根目录**，执行以下命令。

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

按提示选择安装范围、客户端、保存方式和是否添加短触发指令。每一步按回车会采用默认选项，即在当前目录为两个客户端共享一份 Skill，保留现有指令文件。核对预览后输入 `y` 安装。

## 使用方法

在项目中新建会话，使用对应客户端的命令。已经讨论过的问题也可以直接引用前文。

| 客户端 | 示例 |
| --- | --- |
| Codex | `$shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |
| Claude Code | `/shannon-thinking 用凯利公式管理股票仓位时，很难估准胜率。有哪些解决思路？` |

[安装、更新与卸载](user/getting-started.md) · [调用方式与案例](user/overview.md) · [安装参数与故障排查](user/configuration.md)
