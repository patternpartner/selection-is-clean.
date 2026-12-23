# #668: a MUX op (dst = x ? dst : src), from #667's measured result
#667 (probe-build2.js, an unbounded record): in the shipped 8-input world 16-19% of new functions have a top-input half the world ever
recorded, against 58-63% with payments shuffled; both halves 3% against 17%. A choice between two words costs four NANDs in four registers.
TASK_MUX=1 adds it as a seventh task op (drawn one in seven of task draws). Off: all four digests unchanged (c1e71539, 03137c5f, cb245da6,
19a9b957). Node design (one regime, three seeds, 4,000 ticks, opening to 8 inputs): read S, zLo, zQ per CPU-second and per tick, and the
inputs reached. A design reading, not a decision (node worlds are draw order; #397). If zQ per CPU-second is ahead on 3 of 3 by > 1.3x,
register a phone field set; otherwise record and remove.

## RESULT: below the bar on 3 of 3, removed
MUX executes (377,068 in 1,000 ticks on SEED 11). on/off: count 1.37, 1.43, 0.54x; zLo 1.31, 1.30, 0.54x; zQ 1.09, 1.20, 0.51x; zQ per
CPU-second 1.07, 0.89, 0.70x (seed 12's on-arm ran 1.34x the seconds). Registered bar 1.3x on 3 of 3: no. Removed; digests unchanged.
