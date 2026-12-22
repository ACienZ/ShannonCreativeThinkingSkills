# Shannon Thinking

[English](../README.md) · 简体中文

Shannon Thinking 是一款适用于 **Codex** 和 **Claude Code** 的 Skill。它让 Agent 借助克劳德·香农在 1952 年演讲 [《Creative Thinking》](../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) 中介绍的六种思维方法，帮你从不同角度看问题，发现原先没想到的思路。

[安装](#安装) · [使用方法](#使用方法) · [使用指南](user/overview.md)

## 凯利公式在股市中的难点

[凯利公式](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF)是一种资金管理方法。已知各种结果的概率和盈亏幅度，就能算出每次投入多少本金可以让资金的长期复利增长最快。它常用于确定[每次下注的金额和股票交易的仓位](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf)。

在股市里，难点恰好在于估计这些数值。一笔交易有多大概率盈利？赚时能赚多少，亏时会亏多少？即使有历史记录，市场环境变了，过去的估计也可能失效。

下面这段对话摘自用户与 Codex 的一次讨论，回答经过简写。

> **用户**　所以核心痛点是难以估计胜率?
>
> **Codex**　更准确地说，难点在于估计未来各种盈亏结果及其概率。如果事先固定止盈止损条件，并且总能按预期价格成交，就可以把问题简化为估计胜率。
>
> **用户**　利用我们当前项目的skills，分析这个痛点

### Shannon Thinking 带来了哪些思路

使用 Skill 后，Codex 换了一个角度。

> 既然股市中的胜率很难准确估计，那么我们是否可以重新设计交易决策问题，使其不再那么依赖准确的胜率估计？

| 方法 | Codex 提出的方向 |
| --- | --- |
| 简化 | 固定买入和退出规则，只研究在同一类交易中，股价先触及止盈价还是止损价。 |
| 重述 | 把“每笔交易的胜率是多少”换成“这些交易机会中，哪些更有优势”，先尝试给机会排序。 |
| 泛化 | 同时考虑多种可能的收益分布，比较不同仓位在各自最不利情形下的长期增长率。 |
| 分解 | 把财报交易拆成两个问题。公司的业绩会不会超出预期？市场会怎样回应这份财报？ |
| 反演 | 从一个候选仓位倒推它需要多大的胜率优势，进而判断哪些信息值得花时间搜集。 |
| 类比 | 借鉴医学诊断的思路。医生根据检查结果更新判断，投资者也可以逐条分析订单、财报等新信息如何改变原有判断。 |

以财报为例。即使预测对了公司利润的增长，也可能看错股价走势，因为市场或许早已预料到这份好消息。除了“这家公司能赚多少钱”，还有一个值得问的问题。

> 在股价已经反映的预期之外，这份财报还告诉了我们什么？

[使用指南](user/overview.md#六种方法如何用在同一个问题上)介绍每种方法的含义，并展示怎样结合分解和类比继续提问。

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
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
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

## 用户指南

- [安装、更新与卸载](user/getting-started.md)
- [六种思维方法与凯利公式案例](user/overview.md)
- [安装选项、文件路径与故障排查](user/configuration.md)
