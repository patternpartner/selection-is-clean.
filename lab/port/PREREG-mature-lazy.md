# PREREG #524 — the 4x payment table with a lazy refill (`TASK_NFL` 19 + `TASK_LAZYR` 1), mature-restart design

**Why (the measured result that predicts it).** #523: a 4x table removed the 6.7-8.7% of outputs refused by a full table and found
about 1.16x the functions PER TICK in a mature field, but ran 0.88x the ticks, because every tick refilled every live pool (node, 12
inputs: `taskTick` 8.3% at 19, under 2% at 17). `TASK_LAZYR` regrows a pool in closed form when it is touched (payment, the drain, a
prune). Node, 12 inputs, 1,500 ticks, seed 1 (seen, design only): 58.5 s at 17, 63.6 s at 19, **59.1 s at 19 lazy**; functions found
720,932 at 17 (eager and lazy alike), 765,253 at 19 (eager and lazy alike). Lazy is a world change by rounding only.

**Design.** As `PREREG-mature-nfl.md`: copies of #516's wf2-wfix field, alone, 1,300 s, union from its chain. Six runs, one per
launch: A1 C1 C2 A2 A3 C3. A = today's engine (defaults 17, eager); C = the same with defaults `TASK_NFL` 19 and `TASK_LAZYR` 1.
Measure: distinct functions added to the union.

**Rule (as #507's and #523's).** **SHIP** both defaults if the mean of C is at least 1.05x the mean of A AND all three C runs are above
the mean of A. Otherwise both knobs are removed. Reported, not ruled on: ticks, inputs held, refusals. Memory: +17 MB a universe
(+460 MB a 27-universe field) is the price, said in the ship note if it ships.
