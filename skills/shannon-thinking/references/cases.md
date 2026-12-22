# Helping someone use a different perspective

Choose the example closest to the user's question. The Nim machine comes
from Shannon's talk. The other situations are illustrative.

## Would renting another room fix the schedule?

**An organizer asks.** “We have three rooms and two time slots for five
workshops, A through E. Each needs one room for one full slot. The pairs AB,
BC, CD, DE and EA share speakers. Could another room solve this?”

**Start with the decision.** “Keep the room budget for now. Even with an
empty room, a speaker cannot teach two workshops at once.”

**Borrow a method from map coloring.** On a map, neighboring regions need
different colors. Here each workshop is a region, a shared speaker makes
two regions neighbors, and each color represents a **time slot**. Connect
the conflicts. They form a loop.

```text
A ── B
│    │
E    C
 ╲  ╱
  D
```

With two slots, assigning A to the first forces B into the second, C into
the first, D into the second and E into the first. E and A share a speaker.
Swapping the slot names gives the same conflict. This is a graph coloring
problem. The five-edge loop requires a third color.

**Give the organizer a choice.** Ask which is easier to change, the timetable
or who teaches. Offer the schedules directly.

| Change | Slot 1 | Slot 2 | Slot 3 |
| --- | --- | --- | --- |
| Keep every speaker and add a slot | A, C | B, D | E |
| Keep two slots and arrange a substitute to remove the EA conflict | A, C, E | B, D | — |

The second option assumes the substitute creates no new conflicts. Both
schedules fit three rooms. Check room capacity, equipment and availability
separately. The conflict graph captures simultaneous demands on speakers.
A useful check for a revised schedule is to draw a line for each remaining
conflict and see whether any line joins two workshops in the same slot.

## Can I recover the original from a match?

**Shannon's example.** In the [Nim machine, p. 3](claude-shannon-creative-thinking-1952.pdf#page=3),
computing a required number S from the given P would take many relays.
Shannon found the other direction easier. Try a value for S, compute the P
it would imply, and compare it with the given P. Feedback lets the machine
vary S until the two agree. The talk sketches the feedback loop.

**Try the same inversion on a contact sheet.** A photographer needs the exact
number of frames on a lost sheet. The printer fits six frames per row, fills
every row before starting the next and reports four rows. You can still run
its layout preview for any frame count.

| Frames tried | Rows in preview | Decision |
| --- | --- | --- |
| 18 | 3 | Too few |
| 19 | 4 | First match |
| 20 | 4 | A second match defeats the claim that 19 is the answer |
| 24, then 25 | 4, then 5 | The complete range is 19 through 24 |

Ask the photographer for an observation that varies *within* that range. A thumbnail shows two occupied cells in the last row.
That gives `3 × 6 + 2 = 20`. Replay 20 and check both observations. If the
printer allowed blank spacer cells, check the earlier rows too.

## Which step brings an old edit back?

A user types A, then B. Twice you increase the autosave delay. The editor
still sometimes shows A after both saves finish. The requirement is B both
on screen and after reopening.

**Simplify.** Replace typing with two labeled requests. Hold both replies
until the writes finish, then release B's reply before A's. Dropping the
second request makes every test pass by removing the race.

**Restate and decompose.** Ask where A first becomes current again. Record
the durable write order, reply order and displayed value separately. Two
runs can end on the same wrong screen.

| Writes committed | Replies delivered | Screen | Fresh read from storage | Next experiment |
| --- | --- | --- | --- | --- |
| A, B | B, A | A | B | Ignore stale replies in the editor and replay |
| B, A | B, A | A | A | Enforce edit order at the write boundary and replay |

In the second run a screen-only fix can pass until the next reload. Start
with the failing order. Then restore real typing, the original timer and the
network. Replay both reply orders and reopen the document after each run.

For the user, the most useful first question is “After you reopen the
file, which edit do you see?” The answer helps locate the next check.

## Can a tune survive a change of key?

Design a three-note call that singers can start on any comfortable pitch.
A second call must sound different. Both go up and then down, so a sketch
of the contour gives the same symbol for both.

**Analogy.** A hiker can describe a trail by changes in elevation. Moving
the whole trail uphill preserves each signed climb. Map elevation to pitch
in semitones and each climb to the difference between successive notes.

**Generalize.** Adding any constant to all pitches cancels in each difference.
One score now covers every transposition. Try the calls below.

| Pitches | Signed steps | Verdict for the first call |
| --- | --- | --- |
| 60, 64, 62 | +4, −2 | Reference |
| 65, 69, 67 | +4, −2 | Same intervals in a new key |
| 65, 66, 64 | +1, −2 | Same contour, different call |

**Where the analogy ends.** Steps omit rhythm. Restore the intended beat
lengths and play both calls in several keys, in shuffled order. Ask
listeners to identify the calls. Their responses tell the composer
whether the difference survives a change of singer and key.
