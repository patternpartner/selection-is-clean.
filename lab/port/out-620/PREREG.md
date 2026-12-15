# #620 design screen: a founder with a second OUTPUT (TASK_FOUT2=1)

Written before any run. Unseen seeds 21, 22. Worlds: the shipped default (TASKS=1, starts at five inputs and opens), 3,000 ticks;
and a 12-input start (TASK_N0=12 TASK_NMAX=12), 2,500 ticks. Measure: distinct functions found (`seen`) and wall seconds.

- Both seeds of the default world at >= 1.3x seen AND >= 1.15x seen per wall second -> one field design pair (#long, alone, 1,200 s).
- Otherwise: removed, recorded as a null.
Opening (`open.n`) read beside it: a founder that opens later is not better however it counts.

## Node result (registered decision: FAILS)
Default world, 3,000 ticks: seed 21 0.97x seen (1.13x per wall second), seed 22 1.89x (1.61x). Both needed 1.3x: fails on seed 21.
12-input start, 2,500 ticks (read beside): 1.80x and 1.68x seen, 1.93x and 1.98x per wall second.
By the rule above the knob would be removed.

## A NEW experiment, registered after seeing the node numbers (said so plainly)
Node counts are mostly draw order (#397: continuations of one state varied 2x), so a two-seed node bar could not resolve this, and the
bar was my design error. One field DESIGN pair (`field-pair.sh`, default field, both fields together, SECS 1200, from fresh):
- B (TASK_FOUT2 default 1) at >= 1.2x A's distinct functions at 20 minutes, and the size >= 17 count not below 0.9x -> a registered
  decision set of four pairs run alone (A B B A style, #long and the default field each).
- Otherwise removed, and #620 stands as a null.
