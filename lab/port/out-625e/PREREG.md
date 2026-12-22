# #625e: TASK_LOOPRD judged on the DEEP count, a new experiment registered after #625d failed on the count (before any of its runs)

Why: in #625d's design pair and both of its pairs the late count was level (1.10, 1.049, 0.968) while the late count of new functions at
uncapped grade >= 255 (z255) rose 1.36, 1.302, 1.276; node's mean grade 253 against 187. #402 made depth the second ruler; CLAUDE.md:
guard depth with a COUNT, not a mean. Here depth is the PRIMARY measure and the count is the guard. Written second, after the count failed.
Same engines (e625 x-A, x-R), same within-host pair design, 1,500 s mature restarts, same late window (t >= 900 s to the final sample),
all runs NEW: P1 = kA1 then kR1, P2 = kR2 then kA2, P3 = kA3 then kR3; #long (1,200 s, whole-run F): Q1 = mA1 then mR1, Q2 = mR2 then mA2.
SHIP TASK_LOOPRD 1 only if ALL of: (1) every mature pair's late z255 ratio R/A > 1.00 and their geometric mean >= 1.15; (2) the mean late
COUNT ratio >= 0.95; (3) #long (mR1 + mR2) / (mA1 + mA2) >= 0.95. Otherwise defaults stay.

## Result: SHIP (all six runs new, one host, 6.18.44-fc-v2641)
| pair | late count A | late count R | count R/A | late z255 R/A | late ticks R/A |
|---|---|---|---|---|---|
| kA1 / kR1 | 101.7M | 113.5M | 1.116 | 1.369 | 0.853 |
| kA2 / kR2 | 93.5M | 110.8M | 1.184 | 1.423 | 0.840 |
| kA3 / kR3 | 93.1M | 116.9M | 1.256 | 1.552 | 0.878 |
Geometric mean late z255 1.446 (bar 1.15, every pair > 1); mean late count 1.186 (guard 0.95); whole-run totals 1.152, 1.199, 1.284.
#long: mA1 / mR1 40,022,075 / 40,000,268 (0.999), mA2 / mR2 35,379,757 / 41,564,583 (1.175); sum 1.082 (guard 0.95). Rule: SHIP.
Shipped as TASK_LOOPRD 1; TASK_LOOPRD=0 restores fb9d2584 / 0ec9c006 / 890d4a95; new defaults 8193c05f (TASKS), 55f20537 (12 inputs),
d3ee9210 (8 inputs); no TASKS 19a9b957 unchanged.
