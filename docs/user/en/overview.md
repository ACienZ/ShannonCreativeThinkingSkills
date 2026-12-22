# Shannon Thinking user guide

English · [简体中文](../zh-CN/overview.md) · [Documentation](../../README.md)

If you keep coming back to the same approach, ask your agent to look for another way into the problem. Describe what you want to accomplish, which constraints matter, and where you're most uncertain. If you've already discussed the problem, refer back to that conversation.

[Invoking the skill](#invoking-the-skill) · [The Kelly criterion](#the-kelly-criterion) · [References](#references)

## Invoking the skill

After [installation](getting-started.md), start a new session in your project and enter the command for your client followed by your question.

| Client | Example |
| --- | --- |
| Codex | `$shannon-thinking I want to use the Kelly criterion to size stock positions, but the win rate is hard to estimate. Help me explore this problem.` |
| Claude Code | `/shannon-thinking I want to use the Kelly criterion to size stock positions, but the win rate is hard to estimate. Help me explore this problem.` |

If the conversation already covers the Kelly criterion, try “Use Shannon Thinking to explore the difficulty we just discussed.” You can also [add a prompt to `AGENTS.md` or `CLAUDE.md`](getting-started.md#add-a-prompt-to-agentsmd-or-claudemd-optional) to remind your agent to use the skill when a problem is unfamiliar or repeated attempts fail.

## The Kelly criterion

### Why the win rate is hard to estimate

The [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF) finds the fraction of your capital to commit each time to maximize long-run compound growth. People use it to [size bets and stock positions](https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf). Here, a position size is the share of your total capital that goes into one trade.

The calculation requires the possible gains and losses and the probability of each outcome. When you buy a stock, those figures are estimates. Even with detailed trading records, the same rules can produce different results as market conditions change.

Suppose we fix the size of each gain and loss in advance. **How can we estimate the probability that a stock trade will be profitable?**

### Six ways to approach the same problem

The agent used the six methods to explore ways to improve the estimate. Looking at how the estimate influences the decision raised a second question.

**Could we choose a position size that depends less on getting the win rate exactly right?**

| Method | What it means | How it applies here |
| --- | --- | --- |
| Simplification | Hold some conditions fixed to isolate the relationship you care about. | Focus on purchases after earnings announcements. Set a profit target and a stop price. If every trade exits at one of those prices, you only need to predict which price the stock will reach first. |
| Restatement | Ask a different question that makes better use of the information you have. | Which opportunities look stronger than others? An analyst who struggles to assign exact probabilities may still be able to compare how much each company's new orders exceeded market expectations. |
| Generalization | Relax an assumption to find an approach that works across several situations. | Allow win rates, gains, and losses to vary with market conditions. Compare position sizes by how well each performs in its worst plausible scenario. |
| Decomposition | Identify the missing steps between what you know and what you want to conclude. | Will the company deliver the new orders? How much profit will it earn? Will that beat expectations? How much of the good news is already reflected in the stock price? |
| Inversion | Start with a proposed solution and work backward to find what would have to be true. | Pick a position size. Given the possible gains and losses, how often would the trade need to win for capital to grow over time? Does the evidence put the win rate above that threshold? |
| Analogy | Borrow a method from a problem with a similar structure in another field. | Forecasters can group days with similar predicted chances of rain and count how often it rained. Grouping trades by predicted win probability can reveal when a model consistently overestimates the odds. |

### Four lines of research

Combining the six methods led to four questions worth pursuing.

#### How often do comparable trades win?

Use **simplification** to define what counts as a win, then **decomposition** to identify conditions that might affect the outcome. For purchases after earnings announcements, separate cases where earnings beat, met, or fell short of expectations. Comparing the groups can reveal differences hidden by the overall win rate.

#### Can we rank opportunities first and estimate win rates by group?

Combine **restatement** with **analogy**. Rank opportunities using only information available before each purchase. Group past trades by their rank at that time. If higher-ranked trades won more often, the fraction of winners in each group could help estimate the probability of a win for similar opportunities. This borrows an idea from [probability calibration](https://scikit-learn.org/stable/modules/calibration.html).

#### What should change when new evidence arrives?

A doctor updates a diagnosis as test results add to a patient's medical history. By **analogy**, start with past outcomes for similar trades. Then examine how new orders, earnings reports, or policy changes might alter that initial estimate.

Use **decomposition** to trace each piece of evidence to its source. Suppose a chipmaker announces a large order and later reports higher revenue. If that order accounts for the increase, treating the two announcements as independent evidence could count the same news twice. What did the earnings report actually tell us that we didn't already know?

#### How much error can the decision tolerate?

When several win rates seem plausible, use **generalization** to consider them together. For each position size, compare long-run growth across scenarios and record the lowest growth rate. Which position size has the highest of those minimum rates? This is the idea behind the [robust Kelly criterion](https://web.stanford.edu/~boyd/papers/robust_kelly.html).

Use **inversion** to decide what information is worth gathering. If every plausible estimate leads to the same choice, more precision has little value for this decision. If the choice changes, look for evidence that could move the estimated win rate across the threshold.

### How to check feasibility

To explore possibilities, ask the agent for ideas first. Pick one and ask it to investigate the evidence. For example, you could follow up on the ranking idea with this request.

```text
Explore the idea of ranking opportunities and estimating win rates for each group.
What research covers this approach? How do investment firms or quantitative trading platforms use rankings?
Which examples use rankings only to select stocks, and which turn rankings into probabilities of profit?
I have historical prices and earnings reports. What could I try with those, and what data would I still need?
Link to papers, technical documentation, or public implementations. Point out which steps I would need to verify.
```

If you already have an approach and want to learn how others handle its limitations, start with a survey of research and industry practice. Then ask the agent to use the six methods to identify the assumptions behind those approaches and see which ones hold in your situation.

## References

[Shannon's original talk](../../../skills/shannon-thinking/references/claude-shannon-creative-thinking-1952.pdf) · [The six methods](../../../skills/shannon-thinking/references/methods.md)
