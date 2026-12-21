# Worked examples

These illustrative cases use invented inputs. Borrow a test only when it
distinguishes plausible explanations in the current task.

## A search index misses a title

Rebuilding the index twice left the same title missing. Compare the stored
title and the query just before matching. Suppose both display as “Café”
but one ends in a single accented letter and the other in a letter plus a
combining mark. A display comparison hides that difference.

Reduce the failure to two strings. Check whether canonical normalization
on both sides fixes the match. Include “Cafe” as a negative control because
the catalog distinguishes accented titles. Stripping accents would fail it.

If the observed strings instead match exactly, the normalization hypothesis
has lost its basis. Inspect the next boundary, such as the filter applied
after retrieval. Before shipping, restore the full catalog, original display
spelling and previously indexed entries. Test a real query through the full
retrieval path.

## A paper exhibit must work from either entrance

The first layout needs a visitor to read panels in one order. Larger arrows
still leave visitors entering from the other end without context. Restate
the goal as comprehension after either first panel. Work backward from the
one fact that a visitor should be able to retell.

Borrow the structure of a newspaper headline and caption. Give each end a
self-contained introduction and put supporting detail in the middle. Sketch
both walks on paper. Cover one entrance panel at a time and check whether
the other still defines every term needed by the middle panel.

Restore the print area and word limit, then compare both walks again.
This checks layout and prerequisites. Whether visitors remember the fact
remains a question for a reader trial.
