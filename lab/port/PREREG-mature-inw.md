# #506 — INPUT drawn less often (`TASK_INW` 20 -> 10) in a MATURE field (registered before any B run)

**Why:** #489 in fresh 20-minute field pairs: median 1.08 with two of five behind, a size eight pairs cannot resolve (node 1.10-1.11
on three seeds). #505 found the mature-restart design (`mature-run.sh`, #504's field at about eight hours, alone, 1,300 s) quiet: three
runs of the shipped engine found 12.29, 12.51 and 12.16 million new functions (spread 2.9%), and #505's two B runs 12.03 and 12.25.
The artwork's claim lives at hours, so a lever that helps a mature field matters even if 20 minutes cannot see it.

**Runs:** B1, B2, B3 (`TASK_INW=10`), each a fresh copy of the same saved state; the A runs are #505's three shipped runs (za1-za3),
already seen. **SHIP** if all three B runs are above the best A run (12,509,363) AND the mean of B is at least 1.05x the mean of A
(12,320,065): `TASK_INW` defaults to 10. **REMOVED** if the mean of B is below the mean of A. **Otherwise** INCONCLUSIVE, removed.
Universes per input count are reported beside it (inputs are what opening needs).

## Result
B1 12,852,734, B2 11,828,224, B3 12,389,647 (mean 12,356,868) against A 12,288,993 / 12,509,363 / 12,161,840 (mean 12,320,065):
ratio 1.003, B2 below every A. **INCONCLUSIVE by the rule: removed.** Universes per input count the same in all runs.
