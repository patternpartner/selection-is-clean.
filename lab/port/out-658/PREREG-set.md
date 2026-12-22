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
