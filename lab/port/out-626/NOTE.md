# #626 design pair (not a decision): TASK_STEPX 8 with TASK_PAYS 4095 under LOOPRD
#624 removed STEPX 8 because a loop run longer re-read the same neighbour (new per output 0.248 -> 0.202). #625's LOOPRD removed that
cause. Node (out-626/node-*, fresh 12-input, 3,000 ticks, STEPX 4 vs 8): seed 11 2.31x the new functions on 1.44x the wall time (1.60x per
hour), seed 12 1.49x on 1.45x (1.03x); new of paid held; STEPX 8 plateaued at outputs ~21.9 a creature-tick, ~1,095 an epoch, over the
1,023 payment allowance. Mature #625e runs: median 12.6 outputs a creature-tick (p90 ~19), so doubling steps would bind the allowance:
two limits in series (#563/#564), so the arm lifts both. A = engine.html at 3ecd84944728 (shipped); S = same with STEPX 8, PAYS 4095.
One mature restart pair of /home/user/sw601/prof, alone, one host, 1,200 s, dA then dS; read on the last 8 minutes (count and z255).
Decisions written before: late count S/A >= 1.15 with late z255 >= 0.95 -> register a decision set with BOTH rulers named up front
(count primary, deep count a guard and a co-primary bar), else stop here and record a null. Under 1.15 nothing follows whatever z255 says.
