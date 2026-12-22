# Using the six methods

Start with the obstacle the user described. Each method changes something
different about the problem. Use the most promising changes together.

## Simplification

**What can we temporarily hold fixed?** Find the smallest version that
preserves the difficulty. State the assumption and remember when it must
be lifted. A simpler case is useful if it still requires you to solve the
part that made the original hard.

For example, a saving bug may need only two edits. With one edit the bug
disappears because the two replies can no longer arrive out of order.
Keep both edits and remove unrelated activity first.

## Restatement

**Which question would the answer actually settle?** Express the same goal
in terms of a comparison, a sequence of events, a diagram or a different
person's point of view. Explain what the new form makes easier.

When a user asks for an exact probability to compare several opportunities,
a ranking can help them choose which ones to study first. If they also need
an amount to commit, identify the information still missing after ranking.

## Generalization

**What would work across a family of cases?** Let one assumption vary.
Ask whether a known method covers the wider problem, and show how it applies
to the user's particular case.

For an uncertain forecast, consider several plausible sets of outcomes.
One possible goal is to choose the option with the strongest worst-case
performance. Check whether that tradeoff suits the user before adopting it.
Other goals may favor a different option.

## Decomposition

**What must happen between the known facts and the desired outcome?**
Shannon called this structural analysis. Find a chain of intermediate
results. Each link should tell you something the next link needs.

An editor can show an old value even after the latest text has reached
storage. Separate the order of writes from the order of replies. A fresh
read tells you which part to investigate first.

## Inversion

**What would we observe if the proposed answer were right?** Work backward
from the goal to prerequisites, or use a trial answer to reproduce the
givens. Then check the candidate in the original direction.

A match establishes feasibility. If the user needs the original or the
only answer, look for another candidate that fits the same observations.
The [Nim machine and contact sheet](cases.md#can-a-match-identify-the-original)
illustrate the difference.

## Analogy

**Who faces the same problem in another setting?** Identify a solved
problem. Map the objects, relationships and constraints back to the
user's situation. Borrow the part of the solution that depends on those
relationships.

In [the forecasting example](cases.md#what-if-the-win-rate-is-hard-to-estimate),
a rain forecast and a predicted chance of profit are both probabilities for
events we can later observe. Both can be grouped and compared with outcomes.
A trading signal can also influence how people trade, so the relationship
may change as more people act on it.

## Combining methods

Choice of sequence depends on the user's aim. For a new idea, a restatement
may suggest a technique from another field. For a stalled implementation,
work backward to the missing condition, then isolate it in a smaller example.
For a research question, follow promising ideas to primary sources and
documented applications. Explain what remains uncertain in the user's setting.

## Source

Claude Shannon, [*Creative Thinking*](claude-shannon-creative-thinking-1952.pdf),
Bell Labs, March 20, 1952 ([online copy](https://oandre.gal/files/2025/05/Creative-thinking-1952-Claude-Shanon.pdf)).
[Page 1](claude-shannon-creative-thinking-1952.pdf#page=1) discusses motivation.
[Page 2](claude-shannon-creative-thinking-1952.pdf#page=2) covers simplification,
related solved problems (analogy), restatement and generalization.
[Page 3](claude-shannon-creative-thinking-1952.pdf#page=3) continues generalization
and gives structural analysis and inversion.

Shannon supplied the six methods and the Nim example. The depth levels,
collaboration steps and other examples adapt those ideas to work with agents.

Two commentaries offer further perspectives.
[Robert Gallager, section 3](https://www.itsoc.org/sites/default/files/2021-01/NITS-Dec2019_web.pdf#page=11)
discusses the creative work involved in finding a useful decomposition.
[EEPW's commentary](https://www.eepw.com.cn/article/201809/391455.htm)
compares good and bad ways to approach a problem. A useful follow-up for
the editor example is to ask which faulty implementation could still pass
a screen-only check.
