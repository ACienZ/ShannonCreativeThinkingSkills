# Shannon Thinking

English · [简体中文](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/README.zh-CN.md)

Shannon Thinking is a skill for **Codex** and **Claude Code**. It draws on six methods from Claude Shannon’s 1952 talk [*Creative Thinking*](skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) to help you reframe a difficult question and test the ideas you come up with.

**Two accounts make the same 100 trades and win 51. Why does one gain 2.02% while the other loses 5.84%?** The [Kelly criterion example](#the-kelly-criterion-with-an-uncertain-win-rate) shows how an agent can turn a forecasting problem into a calculation you can check.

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

### The Kelly criterion with an uncertain win rate

In [a 1956 paper on information theory](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF), John Kelly studied a question about repeated bets. Given the probabilities and payoffs, what fraction of your current wealth should you stake each time to maximize long-run compound growth?

For stocks, you have to estimate both the chance of winning and the size of each gain or loss. Even if every trade gains or loses exactly 10%, changing the estimated win rate from 51% to 53% moves the Kelly position from **20% to 60%** of the account.

```text
$shannon-thinking I’m studying how to size stock positions with the Kelly criterion.
Suppose I buy at 100 and sell as soon as the price hits 110 or 90.
In 1,000 past trades, 530 hit 110 first. I don’t know the future win rate.
Explore this with all six methods and give me an example I can check.
```

One way the agent reframed the problem was to ask what a small error would cost.

> If I size each position at 60% based on a 53% win rate, what happens if I win only 51 of the next 100 trades?

Replay the same 51 wins and 49 losses in two simulated accounts. Each trade closes at the target price before the next one starts. The position is a fixed fraction of the current balance. Cash earns no interest and trading costs are zero.

| Position | Stock up 10% | Stock down 10% | Account change after 100 trades |
| ---: | ---: | ---: | ---: |
| 20% | +2% | −2% | **+2.02%** |
| 60% | +6% | −6% | **−5.84%** |

With a 60% position, a 6% gain followed by a 6% loss turns 100 into 99.64. Pair each of the 49 losses with a win. The two remaining wins can’t make up the difference.

We can now work backward. **A 60% position overtakes a 20% position at a win rate of about 52%** in this model. To choose between them, we can ask how much evidence the 1,000 trades give us that the win rate exceeds that threshold.

Here’s how each method opens up a different question.

| Method | Question |
| --- | --- |
| Simplification | With the payoffs fixed, which price does the stock hit first, 110 or 90? |
| Restatement | At what win rate does a 60% position start to outperform a 20% position? |
| Generalization | If the win rate could be anywhere from 51% to 55%, which position gives the best worst-case growth? |
| Decomposition | How often do earnings beat expectations? When they do, how often does the stock hit 110 first? |
| Inversion | What win rate makes a 60% position break even in the long run? What rate makes it optimal? |
| Analogy | Borrow a check from weather forecasting. Of the trades given a 53% chance of winning, how many actually won? |

The [worked example in Chinese](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md) explains each method, works backward from position size to win rate, and checks the effects of sampling uncertainty and costs.

## User guides

The detailed guides are available in Simplified Chinese.

- [Installation, updates, and removal](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/getting-started.md)
- [The six methods and the Kelly criterion](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/overview.md)
- [Configuration and troubleshooting](https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/docs/user/configuration.md)
