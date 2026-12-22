# Worked examples

Each example starts with a user's difficulty and shows how a different
question can change the next step. The Nim machine comes from Shannon's talk.

## What if the win rate is hard to estimate?

A user exploring the [Kelly criterion](https://www.kiv.zcu.cz/~vavra/zti/KELLY.PDF)
wants to know how to size a stock position. Even with the possible gain and
loss fixed, they have trouble estimating the probability of a profitable trade.

**Restate the goal.** What decision needs the exact probability? If the
user is choosing which opportunities deserve attention, start by ranking
them. If they are choosing how much to commit, a ranking alone leaves open
how large the advantage might be.

**Borrow a forecasting technique.** Weather forecasters can group days by
the predicted probability of rain and count the days it rained. For each
group of trades with similar predictions, compare the forecast with the
fraction that actually made money. Use predictions recorded before the
outcomes were known. This can reveal where the estimates are consistently
too optimistic.

**Work backward.** For a proposed position and stated payoffs, ask what
win rate would make expected log growth positive. That threshold tells the
user which uncertainty could change the decision. Finding the position that
maximizes growth is a separate question.

**Restore the complications.** Actual gains and losses can vary. Prices can
jump past planned exits, and costs can erode an apparent edge. If several
return distributions remain plausible, [robust Kelly optimization](https://web.stanford.edu/~boyd/papers/robust_kelly.html)
compares the worst growth each position could achieve across that set.

A useful follow-up is to ask which information the user already has.
A report of strong earnings might confirm what the market expected.
What did the report reveal that the price had not already reflected?

## Can a match identify the original?

In the [Nim machine example on page 3](claude-shannon-creative-thinking-1952.pdf#page=3),
Shannon describes a costly calculation from a given P to an unknown S.
The reverse direction was easier. Try a value of S, calculate the implied
P, compare it with the given P and use the difference to adjust S.

**Apply the inversion to a new problem.** A photographer wants the exact
number of frames on a lost contact sheet. The printer fills rows of six
from left to right. The print record shows four rows, and the layout
preview is still available.

| Trial | Preview | What we learn |
| --- | --- | --- |
| 18 frames | Three rows | The fourth row requires another frame. |
| 19 frames | Four rows | This is the smallest possible count. |
| 20 frames | Four rows | More than one answer fits. |
| 24 and 25 frames | Four and five rows | The largest possible count is 24. |

A useful reply is “The record narrows it to 19 through 24 frames. Can you
see how many cells are occupied in the last row?” If a thumbnail shows two,
the first three full rows and those two frames give 20. Preview that count
and check both the row count and the last row.

## Why does an old edit come back?

A user types A and then B. Increasing the autosave delay twice has not
solved the problem. Sometimes the screen returns to A after both saves.
The user needs B to remain visible and survive reopening.

**Simplify.** Send two labeled edits. Hold the replies until both writes
finish, then deliver B's reply before A's. Record the order in which the
writes reached storage.

**Decompose.** The same screen can hide two different faults. Ask the
user what they see after reopening the file, or read it from storage.

| Writes committed | Replies delivered | Screen | Fresh read | Next step |
| --- | --- | --- | --- | --- |
| A, B | B, A | A | B | Ignore stale replies in the editor and replay the sequence. |
| B, A | B, A | A | A | Enforce edit order when writing to storage and replay. |

In the second case, a change to the display alone could appear to work
until the file is reopened. Restore normal typing and the original timer.
Try both reply orders and check the screen and a fresh read each time.
