# Finding a different next move

Choose the obstacle you recognize. Each section starts with an idea from
the talk and ends with a practical check for an agent.

## Simplification

**Too much is happening at once.** Strip away detail until a smaller version
can be solved. Shannon warns that removing too much can leave you solving
another problem entirely.

Keep one observation that shows the difficulty is still present. If a failure
vanishes as you shrink the case, restore the last thing you removed and vary
it alone. Record each omission alongside the check that will put it back.
Keep permissions and safety limits in force throughout.

## Restatement

**Every proposal repeats the same assumption.** Describe the same outcome in
several ways and put them side by side. A user sees a lost edit. The database
sees ordered writes. The screen sees replies arriving. Which views can disagree?

Find an observation that tells those views apart. Check that the new wording
still honors explicit requirements, including any method the user mandated.

## Generalization

**One detail keeps spawning special cases.** Let that detail vary. Ask which
rule would hold for the whole family, including the original instance. A
change of representation preserves one question. Generalizing asks it for
many possible inputs.

Try a case near the limit of the rule. Verify its assumptions on the actual
input and specialize the result. Implement only what the user needs.

## Decomposition

**The destination is clear but a step is missing.** Shannon calls this
structural analysis. Find an intermediate result you can obtain from the
givens and use in the next step. Repeat until the chain reaches the goal.

Test the handoff between adjacent steps. If you cannot say what one step
supplies to the next, change the split. Build a rough working path, then
remove redundant steps while comparing with that working version.

## Inversion

**Checking a candidate looks easier than finding one.** Suppose the unknown
answer were given. Could you recover the starting information? In the
[Nim example](cases.md#can-i-recover-the-original-from-a-match), the easier
direction and feedback replace an expensive direct calculation.

For planning, work backward from success to prerequisites, then verify each
step forward. A necessary condition may still leave several possibilities.
If the task requires the original or the only solution, actively seek a
second match. For a task that accepts any feasible answer, verify one and stop.

## Analogy

**Another field has already solved something close.** Shannon suggests two
shorter jumps. Connect your problem to a familiar one with a known solution,
then translate that solution back.

Identify which relationships make the borrowed solution work. Pick a
difference that could break one of them and test it in the target setting.
A familiar name or shape alone gives little evidence.

## Source

Claude Shannon, [*Creative Thinking*](Creative-thinking-1952-Claude-Shanon.pdf),
Bell Labs, March 20, 1952 ([online copy](https://oandre.gal/files/2025/05/Creative-thinking-1952-Claude-Shanon.pdf)).
[Page 1](Creative-thinking-1952-Claude-Shanon.pdf#page=1) discusses motivation.
[Page 2](Creative-thinking-1952-Claude-Shanon.pdf#page=2) covers simplification,
related solved problems (analogy), restatement and generalization.
[Page 3](Creative-thinking-1952-Claude-Shanon.pdf#page=3) continues generalization
and gives structural analysis and inversion. Shannon offers no fixed sequence
or measured success rate.

The workflow, depth levels, triggers, checks and recovery rules are modern
adaptations. Three later explanations inform the exercises.

- [Robert Gallager, section 3](https://www.itsoc.org/sites/default/files/2021-01/NITS-Dec2019_web.pdf#page=11)
  explains why finding a useful split is itself creative work. In the editor
  case, separating writes from replies makes a hidden difference observable.
- [EEPW's commentary](https://www.eepw.com.cn/article/201809/391455.htm)
  contrasts the best and worst ways to solve a problem. Try asking which
  bad result would pass your test. This probes the test's weakness. The Nim
  machine instead exchanges what is given and what is sought.
- [Why QQ's video](https://www.youtube.com/watch?v=zfb7xij_3-8)
  illustrates shrinking a bug (2:30) and getting a rough version working
  before optimizing (5:30). The editor example combines both ideas.
