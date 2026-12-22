# #658 decision set: the value rule (TASK_ZREFUSE 50) in fresh desktop fields

Registered before the first decision run. Engines: `out-656/x-A.html` (shipped, git a85a1ba19ecf) and `out-656/x-B.html` (the same with
TASK_ZREFUSE default 50). Three NEW pairs of fresh default fields (fresh profiles; the design pair does not count). Each pair: 8 launches
in the order A1 B1 B2 A2 A3 B3 B4 A4, each one arm alone on all four cores, 1,260 s a leg, chained per arm (`fset.sh <pair> <arm> <leg>`).
One host: every launch logs `uname -r` and the CPU; a pair whose legs span two hosts is rerun on one.

- **Primary:** deep structured new functions (zQ) summed over legs 3-4, B/A >= 1.5 in 3 of 3 pairs.
- **Guards** (each pair): count (S) legs 3-4 B/A >= 0.85; mean inputs held at the end of leg 4 B >= A - 0.25; no universe under 500 at
  any leg's end in B.
- **SHIP** if the primary and every guard hold: TASK_ZREFUSE 50 becomes the default where TASK_NMAX >= 10 (the desktop world; the phone
  world is the #656 night pair's decision). `TASK_ZREFUSE=0` restores. Horizon stated: 84 minutes from a fresh start; a night on the
  shipped engine follows (the measuring session).
- Primary holds but a guard fails: NOT shipped; recorded with the failing guard.
- Primary fails: NOT shipped.
- No early stop.

## RESULT of the set as registered: NOT SHIPPED (pair 1 fails the collapse guard)
Pair 1: zQ legs 3-4 B/A 2.623 (primary holds), count 1.373, inputs held A 8.56 B 8.78, one host. But universe 2 of B ended legs 1-3
at 274, 249 and 297 creatures (guard: none under 500). Its law column shows why: the cosmos was trialling BIRTH_ENERGY_COST 0.25 ->
1.647 (a birth 6.6 times dearer) from leg 1; the trial was judged and reverted in leg 4 and the universe ended at 1,718. That is
#579's mechanism (a cosmos trial of a dearer birth), not a refusal: the universe refused 35k payments in leg 1 against millions
elsewhere. By the registered rule a guard failure means NOT shipped, and with 3 of 3 required the set cannot pass, so its pairs
2-3 are not run under it.

# #658b: the same set with the collapse guard corrected (a NEW experiment, registered before pair 2 is read)
Everything as above except the collapse guard, and the pairs are 2, 3 and 4 (all unseen; pair 2's A1 is running as this is written
and has not been read). **Collapse guard:** no universe of B under 500 at a leg's end UNLESS that universe's law column (slot index
14) shows an active trial of BIRTH_ENERGY_COST above 0.25 at that sample; AND the number of B universe-leg-ends under 500 inside such
trials is at most A's plus 2 (so a rule that provokes the cosmos's dearer-birth trials still shows). Primary (zQ legs 3-4 B/A >= 1.5,
3 of 3), the other guards and the ship rule are unchanged.

## #658b RESULT: SHIPPED (3 of 3)
| pair | zQ legs 3-4 B/A | S legs 3-4 B/A | inputs held end leg 4 A / B | B under 500 | hosts |
|---|---|---|---|---|---|
| 2 | 4.053 | 1.127 | 8.70 / 9.00 | none | 1 |
| 3 | 2.105 | 1.001 | 9.00 / 8.85 | none | 1 |
| 4 | 2.576 | 1.177 | 9.33 / 9.11 | none | 1 |
No dearer-birth trial dips in either arm. `TASK_ZREFUSE` defaults to 50 where TASK_NMAX >= 10 (engine b6cfeecb6c7f / sha1 fa4099e44a65).
Digests: TASK_ZREFUSE=0 gives the old TASKS d3c82224 and 12-input 2d79dabd; 8 inputs 1cd4ca31 and no TASKS 19a9b957 unchanged; new
defaults TASKS c1e71539, 12-input 03137c5f (`dig/`). Horizon: 84 minutes from a fresh start.
