# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking is a skill for AI agents built around the six problem-solving methods Claude Shannon described in his 1952 talk [*Creative Thinking*](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf).

It aims to draw on an agent’s knowledge across disciplines to help you identify what matters most in a complex problem, spot patterns shared by seemingly unrelated problems, and uncover approaches you might otherwise overlook.

[Installation](#installation) · [Optional prompt](#add-a-prompt-to-agentsmd-or-claudemd-optional) · [Usage](#usage) · [Example](#example--sizing-stock-positions-with-the-kelly-criterion) · [Documentation](#documentation)

## Installation

### 1. Install with npx

Run the following command from your project root. You’ll need Node.js 22.20.0 or later, npm, Git, and read access to this repository.

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) installs `shannon-thinking` directly from GitHub and leaves `AGENTS.md` and `CLAUDE.md` unchanged. Append `-a codex` or `-a claude-code` to target a specific client. Add `-g` to use the skill across projects.

After installation, you can [append a prompt to `AGENTS.md` or `CLAUDE.md`](#add-a-prompt-to-agentsmd-or-claudemd-optional).

<details>
<summary>Let the installer add a prompt to AGENTS.md or CLAUDE.md (optional)</summary>

To have the installer append [the prompt below](#add-a-prompt-to-agentsmd-or-claudemd-optional) to your agent’s instructions, use the project installer in place of the command above.

Download the `.tgz` file from **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) to your Downloads folder. On macOS or Linux, run this command from your project root.

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

The installer prompts are in Chinese. Press Enter to accept the default for each option, or enter the number of your choice.

| Prompt | Options |
| --- | --- |
| 安装范围 · Scope | `1` Current project (default) · `2` All projects for this user |
| 客户端 · Client | `1` Both (default) · `2` Codex · `3` Claude Code |
| 保存方式 · Storage for both clients | `1` Share one copy through a symlink (default) · `2` Keep separate copies |
| Final question · Add a prompt to the agent’s instructions | `1` Skip (default) · `2` Append the prompt |

Choose `2` for the last question to add the prompt. Review the file paths and prompt text, then type `y` to confirm.

</details>

### 2. Install manually

Download `shannon-thinking-<version>.zip` from **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest). Extract it and copy the entire `shannon-thinking/` folder into the directory for your client and scope.

| Client | Current project | All projects for this user |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

After installation, you can [append a prompt to `AGENTS.md` or `CLAUDE.md`](#add-a-prompt-to-agentsmd-or-claudemd-optional).

## Add a prompt to AGENTS.md or CLAUDE.md (optional)

After either installation method, you can add the same prompt to tell your agent when to use `shannon-thinking`. Choose the file that matches your client and installation scope. Project paths are relative to the project root.

| Client | Current project | All projects for this user |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

Append the following prompt to the end of the file. Create the file if needed. Skip this step if the installer already added the prompt.

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains, open-ended research or design, tradeoffs across multiple constraints, or alternative approaches.
Reconsider it when attempts repeat, stall or grow unwieldy.
Skip routine tasks with a reliable path.
```

Save the file and start a new session. To remove a prompt you added manually, delete just that text.

## Usage

Start a new session in your project. You can describe the problem in the prompt or refer to an earlier part of the conversation.

| Client | Example |
| --- | --- |
| Codex | `$shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. How could I approach this?` |
| Claude Code | `/shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. How could I approach this?` |

## Example · Sizing stock positions with the Kelly criterion

The [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF) is a way to decide how much of your capital to commit at a time. Given the possible gains and losses and their probabilities, it finds the fraction that maximizes long-run compound growth. Common applications include [sizing bets and stock positions](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf). A position size here means the share of your capital invested in one trade.

In the stock market, the inputs are hard to estimate. How likely is a trade to make money? How much could it gain or lose? Will past results still apply when market conditions change?

Suppose we fix the size of a gain and the size of a loss in advance. One question remains.

**How can we estimate the probability that a stock trade will be profitable?**

### Six ways to approach an uncertain win rate

Using Shannon Thinking, the agent explored ways to improve probability estimates and ways to make decisions less sensitive to errors in those estimates.

| Method | Where it leads |
| --- | --- |
| Simplification | Focus on one type of trade, such as buying after an earnings announcement. Set a profit target and a stop. If every trade exits at one of those prices, the prediction comes down to which price the stock will hit first. |
| Restatement | It may be easier to rank opportunities than to assign each one an exact probability. Group past trades by the rank they received before entry, then look at how often trades in each group made money. |
| Generalization | Allow a range of plausible win rates. For each position size, find the lowest growth rate it would produce across that range. Which position holds up best under those conditions? |
| Decomposition | A good earnings forecast can still lead to a bad stock prediction. Separate what the company will earn, what the market already expects, and how the price tends to react when earnings surprise investors. |
| Inversion | Start with a proposed position. Given the gains and losses, what win rate would it take for the account to grow over time? Focus on evidence that could put the win rate on either side of that threshold. |
| Analogy | Weather forecasters can group days with similar rain forecasts and count how often it actually rained. Group trades by predicted win probability in the same way to see where a model tends to be overconfident. |

### Investigating how rankings work in practice

If ranking opportunities sounds promising, ask the agent to investigate.

> How do researchers rank trading opportunities? Find examples of investment firms or trading platforms using rankings in practice. Which approaches also turn a rank into a probability of profit? If I only have price histories and earnings reports, which approaches could I try and what other data would I need? Link to original sources and explain your reasoning.

The [full example in Chinese](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md) shows how the six methods led to four lines of research.

## Documentation

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and the Kelly criterion](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
