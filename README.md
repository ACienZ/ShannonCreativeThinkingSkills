# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking is a skill for **Codex** and **Claude Code**. It draws on six methods from Claude Shannon’s 1952 talk [*Creative Thinking*](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) to help you look at a problem from different angles and discover possibilities you might have missed.

[Installation](#installation) · [Usage](#usage) · [User guides](#user-guides)

## Applying the Kelly criterion to stocks

The [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF) gives the fraction of your capital to commit each time to maximize long-run compound growth, given the possible gains, losses and their probabilities. People use it to [size bets and stock positions](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf).

In the stock market, those inputs are hard to estimate. How likely is a trade to make money? How much could it gain or lose? Even a long trading record may tell you little about what happens when market conditions change.

Here’s an exchange with Codex, translated and condensed from Chinese.

> **User** — So the main difficulty is estimating the win rate?
>
> **Codex** — More broadly, it’s estimating which returns are possible and how likely each is. If you set a profit target and a stop and can always exit at those prices, the question simplifies to estimating the win rate.
>
> **User** — Use the skills in our current project to analyze that difficulty.

### Six directions the agent suggested

After using the skill, Codex turned the question around.

> If a stock trade’s win probability is so hard to estimate, could we design the decision to depend less on getting that probability exactly right?

| Method | Direction suggested by Codex |
| --- | --- |
| Simplification | Fix the entry and exit rules for one kind of trade. Track which price the stock hits first, the profit target or the stop. |
| Restatement | Turn the task of predicting an exact probability for every trade into a ranking problem. Which opportunities look more promising than the others? |
| Generalization | Consider a range of plausible return distributions. Which position offers the best growth under the least favorable distribution? |
| Decomposition | For an earnings trade, separate the likelihood of an earnings surprise from the market’s reaction to it. |
| Inversion | Start with a proposed position. Work backward to the win rate it would require, then ask which information is worth gathering. |
| Analogy | Doctors update a diagnosis as test results come in. In the same way, ask how each new order or earnings report changes your initial view of a trade. |

You can predict a company’s profit growth correctly and still get the stock’s direction wrong. The market may already expect that good news. Alongside “How much will the company earn?” there’s another question worth asking.

> What does this earnings report tell us beyond what the stock price already reflects?

The [user guide in Chinese](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md) explains each method and shows how to combine decomposition and analogy to find a new line of inquiry.

## Installation

Sign in with a GitHub account that has access to this private repository. Download one of the following files from [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest).

| Asset | Use it for |
| --- | --- |
| `.tgz` | Interactive installation with `npx`, updates, and removal. Requires Node.js 22.20.0 or later and npm. |
| `.zip` | Manual installation. Extract `shannon-thinking/` into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code in your project. |

### Install with npx

Save the `.tgz` file in your Downloads folder. On macOS or Linux, run this command **from the root of the project** where you want to use the skill.

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

The installer prompts are in Chinese. Press Enter to accept a default, or enter the number of your choice.

1. **Scope** — `1` installs in the current project, `2` installs for your user account.
2. **Client** — `1` selects both clients, `2` selects Codex, `3` selects Claude Code.
3. **Storage** — For both clients, `1` shares a single copy through a symlink, `2` keeps separate copies.
4. **Trigger** — `1` skips this step. Choose `2` to add a short instruction that reminds the agent to use the skill for unfamiliar tasks or when progress stalls.

Review the file paths and enter `y` to install.

## Usage

Start a new session in your project. To request the skill directly, begin your message with `$shannon-thinking` in Codex or `/shannon-thinking` in Claude Code. If you added the optional instruction, you can describe the problem in your own words and let the agent choose.

## User guides

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and the Kelly criterion](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
