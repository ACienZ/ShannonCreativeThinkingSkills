# Finding a different next move

Use the section that fits the obstacle. The questions and checks below adapt
Shannon's ideas for agents.

## Simplification

Keep a witness of the difficulty, such as an input that fails, a pair of
conflicting constraints or the visual detail a design must preserve. Shrink
the problem until removing one more feature loses that witness. If a toy case
works only because the obstacle disappeared, put that feature back first.

Pair each temporary omission with a concrete check. For example, a single
worker can establish parsing correctness. Replay two overlapping workers to
check the original ordering requirement. Never suspend safety or permissions.

## Restatement

Ask what the user would observe if the requested method worked. Try another
representation, such as a timeline for a race, a table for a policy, or a
listener's experience for a composition. A useful restatement suggests a
different experiment. Check that the user's explicit requirements still hold
in both descriptions.

## Generalization

Vary one fixed detail. Look for an invariant, a known family of problems or a
counterexample. Check the assumptions of any general result on this instance.
Apply only the part that helps. A general explanation can still lead to a
one-off solution.

## Decomposition

Find the missing result that would let two known pieces connect. Check that
handoff in isolation, then put together a rough end-to-end version. Keep the
working version as a comparison while removing costly or redundant steps.
Working components alone leave their interactions untested.

## Inversion

Start from a checkable end state and infer its prerequisites. Try exchanging
inputs and outputs where the reverse operation is simpler. Multiple inputs
may yield one output. Run candidates forward to establish which actually work.
A known cause of failure can eliminate a candidate, but avoiding that cause
alone does not establish success.

## Analogy

Identify a solved problem. Map its objects, relationships and constraints
onto the new one, then map the solution back. Name a difference that could
invalidate the transfer. Probe it before borrowing an algorithm, tool or design.
An analogy can suggest a hypothesis. Evidence from the target decides it.

## Source

Claude Shannon, [*Creative Thinking*](https://oandre.gal/files/2025/05/Creative-thinking-1952-Claude-Shanon.pdf),
Bell Labs, March 20, 1952. The talk connects curiosity and a desire to improve
existing solutions with techniques for getting past a mental rut.

In the linked transcript, page 2 covers simplification, seeking related solved
problems (analogy), restatement and the start of generalization. Page 3 continues
generalization and describes structural analysis (decomposition) and inversion,
including a feedback design for a machine that plays Nim.

The talk offers techniques, with no prescribed sequence or measured success
rate. The five phases, effort levels, trigger rules, evidence checks, recovery
procedure and examples are contemporary guidance for agents.
