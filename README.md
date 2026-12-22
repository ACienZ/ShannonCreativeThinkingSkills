# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking is a skill for AI agents built around the six problem-solving methods Claude Shannon described in his 1952 talk [*Creative Thinking*](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf).

An agent can help you isolate the constraints that matter, rephrase a vague goal, and break it into questions you can tackle individually. When the problem is unfamiliar, it can look for a general rule, borrow a solution from another field, or work backward from the outcome you want to identify missing steps.

[Installation](#installation) · [Usage](#usage) · [User guides](#user-guides)

## Applying the Kelly criterion to stocks

The [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF) is a way to decide how much of your capital to commit at a time. Given the possible gains and losses and their probabilities, it finds the fraction that maximizes long-run compound growth. Common applications include [sizing bets and stock positions](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf). A position size here means the share of your capital invested in one trade.

In the stock market, the inputs are hard to estimate. How likely is a trade to make money? How much could it gain or lose? Will past results still apply when market conditions change?

Suppose we fix the size of a gain and the size of a loss in advance. One question remains.

**How can we estimate the probability that a stock trade will be profitable?**

### Six directions the agent proposed

Using Shannon Thinking, the agent explored ways to improve probability estimates and ways to make decisions less sensitive to errors in those estimates.

| Method | Where it leads |
| --- | --- |
| Simplification | Focus on one type of trade, such as buying after an earnings announcement. Set a profit target and a stop. If every trade exits at one of those prices, the prediction comes down to which price the stock will hit first. |
| Restatement | It may be easier to rank opportunities than to assign each one an exact probability. Group past trades by the rank they received before entry, then look at how often trades in each group made money. |
| Generalization | Allow a range of plausible win rates. For each position size, find the lowest growth rate it would produce across that range. Which position holds up best under those conditions? |
| Decomposition | A good earnings forecast can still lead to a bad stock prediction. Separate what the company will earn, what the market already expects, and how the price tends to react when earnings surprise investors. |
| Inversion | Start with a proposed position. Given the gains and losses, what win rate would it take for the account to grow over time? Focus on evidence that could put the win rate on either side of that threshold. |
| Analogy | Weather forecasters can group days with similar rain forecasts and count how often it actually rained. Group trades by predicted win probability in the same way to see where a model tends to be overconfident. |

### Following up on an idea

If ranking opportunities sounds promising, ask the agent to investigate.

> How do researchers rank trading opportunities? Find examples of investment firms or trading platforms using rankings in practice. Which approaches also turn a rank into a probability of profit? If I only have price histories and earnings reports, which approaches could I try and what other data would I need? Link to original sources and explain your reasoning.

The [full example in Chinese](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md) shows how the six methods led to four lines of research.

## Installation

The installer supports **Codex** and **Claude Code**. Sign in with a GitHub account that has access to this repository. Choose a file under **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest).

| Method | File | What you get |
| --- | --- | --- |
| Interactive | `.tgz` | Choose clients and scope, then use the same tool to update or uninstall. Requires Node.js 22.20.0 or later, npm and npx. |
| Manual | `.zip` | Extract `shannon-thinking/` into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code in your project. |

### Install with npx

On macOS or Linux, save the `.tgz` file in your Downloads folder. Run this command **from the root of the project** where you want to use the skill.

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

The prompts are in Chinese. Enter a number or press Enter to accept the default in each row.

| Prompt | Options |
| --- | --- |
| 安装范围 · Scope | `1` Current project (default) · `2` All projects for this user |
| 客户端 · Client | `1` Both (default) · `2` Codex · `3` Claude Code |
| 保存方式 · Storage for both clients | `1` Share one copy through a symlink (default) · `2` Keep separate copies |
| 短触发指令 · Reminder | `1` Leave instruction files alone (default) · `2` Add a reminder to use the skill on unfamiliar or stalled tasks |

Check the paths in the preview. Type `y` to install or `q` to cancel.

## Usage

Start a new session in your project. You can describe the problem in the prompt or refer to an earlier part of the conversation.

| Client | Example |
| --- | --- |
| Codex | `$shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. How could I approach this?` |
| Claude Code | `/shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. How could I approach this?` |

## User guides

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and the Kelly criterion](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
