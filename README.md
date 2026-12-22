# Shannon Thinking

English · [简体中文](README.zh-CN.md)

Shannon Thinking is a skill for AI agents based on the six problem-solving methods Claude Shannon presented in his 1952 talk [*Creative Thinking*](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf).

Its aim is to help you draw on an agent’s knowledge across disciplines to find the crux of a problem, recognize patterns in seemingly unrelated situations, and discover approaches you might have overlooked.

[Installation and setup](#installation-and-setup) · [Usage](#usage) · [Documentation](#documentation)

## Installation and setup

Both methods work with Codex and Claude Code. Once installed, you can [invoke the skill](#invoking-the-skill) directly or [add a prompt](#add-a-prompt-to-agentsmd-or-claudemd-optional) to tell your agent when to use it on its own.

### 1. Install with npx

With Node.js 22.20.0 or later, npm, and Git installed, run this command from your project root. No GitHub sign-in is required.

```sh
npx skills add ACienZ/ShannonCreativeThinkingSkills
```

Select your clients and installation scope, then confirm the preview. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) installs the skill from the public repository and leaves `AGENTS.md` and `CLAUDE.md` unchanged. Append `-a codex` or `-a claude-code` to target one client. Add `-g` to install for all your projects.

<details>
<summary>Let the installer add a prompt to AGENTS.md or CLAUDE.md</summary>

To have the project installer write the prompt for you, use the following command in place of the one above. Download the `.tgz` file from **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest) to your Downloads folder. On macOS or Linux, run this command from your project root.

<!-- x-release-please-start-version -->
```sh
npx --yes --package="$HOME/Downloads/shannon-thinking-0.2.0.tgz" shannon-thinking
```
<!-- x-release-please-end -->

The installer asks in Chinese. Press Enter to accept the default or type the number of your choice.

| Question | Options |
| --- | --- |
| Scope | `1` Current project (default) · `2` All projects |
| Client | `1` Both (default) · `2` Codex · `3` Claude Code |
| Storage for both clients | `1` Share via a symlink (default) · `2` Keep separate copies |
| Add the prompt | `1` Skip (default) · `2` Append the prompt |

Choose `2` for the last question to add the prompt. Review the paths and prompt text, then type `y` to install.

</details>

### 2. Install manually

Download `shannon-thinking-<version>.zip` from **Assets** on [GitHub Releases](https://github.com/ACienZ/ShannonCreativeThinkingSkills/releases/latest). Extract it and copy the entire `shannon-thinking/` folder into the directory below for your client and scope. Project paths are relative to the project root.

| Client | Current project | All your projects |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

### Add a prompt to AGENTS.md or CLAUDE.md (optional)

This prompt asks your agent to use Shannon Thinking when a task is unfamiliar, constraints compete, or repeated attempts fail.

Append the prompt to the file for your client and installation scope. Create the file if needed. If your project uses custom instructions, [check which file your client reads](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/en/configuration.md#where-the-installer-writes-the-prompt) first. Skip this step if the installer already added the prompt.

| Client | Current project | All your projects |
| --- | --- | --- |
| Codex | `AGENTS.md` | `~/.codex/AGENTS.md` |
| Claude Code | `CLAUDE.md` | `~/.claude/CLAUDE.md` |

```text
Read and apply `shannon-thinking` for unfamiliar tools or domains,
open-ended research or design, tradeoffs across multiple constraints,
or alternative approaches. Reconsider it when attempts repeat, stall
or grow unwieldy. Skip routine tasks with a reliable path.
```

Save the file and start a new session. To remove a prompt you added manually, delete that paragraph.

## Usage

### Invoking the skill

Start a new session in your project. Enter the command for your client followed by a question. If you’ve already discussed the problem, you can refer to the earlier conversation.

| Client | Example |
| --- | --- |
| Codex | `$shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. What approaches could I try?` |
| Claude Code | `/shannon-thinking I want to use Kelly to size stock positions, but the win rate is hard to estimate. What approaches could I try?` |

### Worked example with the Kelly criterion

The [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF) is a way to decide [how much to bet or invest in a stock](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf). Given the possible gains and losses and their probabilities, it finds the fraction of your capital to commit each time to maximize long-run compound growth.

In the stock market, those inputs are hard to estimate. How likely is a trade to make money? How much could it gain or lose? Will past results still apply when market conditions change?

Suppose we fix the size of each gain and loss in advance. **How can we estimate the probability that a trade will be profitable?**

The agent used Shannon Thinking’s six methods to explore ways to improve the estimate. Two of them, generalization and inversion, raised a second question.

**Could we choose a position size that depends less on getting the win rate exactly right?**

| Method | Where it leads |
| --- | --- |
| Simplification | Focus on purchases after earnings announcements. Set a profit target and a stop. If every trade exits at one of those prices, the prediction comes down to which price the stock hits first. |
| Restatement | Which opportunities look stronger than others? Group past trades by their rank before entry, then compare win rates across groups to see whether rank helps estimate probability. |
| Generalization | Allow a range of plausible win rates. Compare the worst long-run growth rate for each position size to see which choice holds up best when the estimate is wrong. |
| Decomposition | Why might a stock fall when profits rise? Examine reported earnings, market expectations, and how much good news the price already reflected before the announcement. |
| Inversion | Start with a proposed position size. Given the gains and losses, how often would the trade have to win for capital to grow over time? Look for evidence that puts the win rate on either side of that threshold. |
| Analogy | Weather forecasters can group days with similar rain forecasts and count how often it rained. Group trades by predicted win probability to find where a model tends to overestimate the odds. |

To pursue the ranking idea, you could ask the agent to investigate further.

> How do researchers rank trading opportunities? How do investment firms use rankings? Which methods turn ranks into probabilities of profit? If I only have price histories and earnings reports, what could I try and what data would I still need? Link to papers, technical documentation, or public implementations.

The [full example](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/en/overview.md#four-lines-of-research) shows how the six methods combine into four lines of research.

## Documentation

- [Documentation index](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.md)
- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/en/getting-started.md)
- [User guide and worked example](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/en/overview.md)
- [Installer settings and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/en/configuration.md)
