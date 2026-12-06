# PREREG #523 — a bigger payment table (`TASK_NFL` 19 against 17), mature-restart design

**Why.** In a mature field (#516's wf2-wfix field restarted on today's engine, 420 s, every universe's output counters, the new
`seen().ev` / field-rate column 12) 6.7% of all outputs were refused because the payment table was 90% full (`tEv.full`: 2.39M in
about 7 minutes across 27 universes, against roughly 7M new functions found). The table is pruned only at epoch boundaries (slot
indices are held across an epoch), so a wide world that creates more than about 29,000 slots an epoch hits the stop mid-epoch. In node
(a world held at 12 inputs, 1,500 ticks) 94% of refused outputs are functions the world has never paid (seeds 1, 2: 130,089 of
138,536 and 203,875 of 221,406). Design look in node, seen seeds 1-2: functions found at 17 / 18 / 19 = 720,932 / 734,422 / 765,253
and 721,361 / 775,317 / 791,604; at 19 nothing is refused. A capacity, not a judge (#456's pattern).

**Change.** `TASK_NFL` (log2 of the table's slots; default 17, clamped 17-20). Arm B is the engine with default 19. The table's
memory is about 44 bytes a slot: 5.8 MB a universe at 17, 23 MB at 19 (+460 MB for a 27-universe field).

**Design.** `mature-run.sh`'s design on copies of #516's wf2-wfix field (151 minutes, port 8962), alone on the machine, 1,300 s,
union carried from that field's chain. Six runs, one per launch, in this order: A1 B1 B2 A2 A3 B3. A = today's engine (17), B = the same
with 19. Frozen copies. Measure: distinct functions added to the union (F_end - F_start at the first and last samples).

**Rule (as #507's).** **SHIP** (default 19) if the mean of B is at least 1.05x the mean of A AND all three B runs are above the mean
of A. Otherwise the default stays 17 and the knob is removed. Reported beside it, not ruled on: ticks, inputs held, the `full` share.

## Result
| run | functions added | ticks | refused (full) |
|---|---|---|---|
| A1 | 22,254,492 | 63,131 | 8.1% |
| B1 | 22,801,647 | 56,205 | 0 |
| B2 | 23,713,432 | 58,030 | 0 |
| A2 | 23,462,868 | 66,793 | 8.7% |
| A3 | 23,056,472 | 64,151 | 8.4% |
| B3 | 24,353,571 | 61,005 | 0 |
Mean B / mean A = 23,622,883 / 22,924,611 = **1.030x**; B1 is below A's mean. **NOT SHIPPED: the default stays 17 and the knob is
removed** (the slot hash keeps its derived shift, byte-identical). Per tick B found about 1.16x, on 0.88x the ticks: the per-tick
pool refill runs over every live slot, so a 4x table makes every tick dearer (node, 12 inputs: `taskTick` 8.3% of time at 19 against
under 2% at 17). A byte-identical lazy refill does not pay (a pool's exact catch-up runs to ~1,750 steps and a prune must bring every
kept pool up to date); a closed-form refill would change floating-point values: a world change and a new experiment, not run.
