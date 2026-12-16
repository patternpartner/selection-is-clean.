# #626 design pair (not a decision): TASK_STEPX 8 with TASK_PAYS 4095 under LOOPRD
#624 removed STEPX 8 because a loop run longer re-read the same neighbour (new per output 0.248 -> 0.202). #625's LOOPRD removed that
cause. Node (out-626/node-*, fresh 12-input, 3,000 ticks, STEPX 4 vs 8): seed 11 2.31x the new functions on 1.44x the wall time (1.60x per
hour), seed 12 1.49x on 1.45x (1.03x); new of paid held; STEPX 8 plateaued at outputs ~21.9 a creature-tick, ~1,095 an epoch, over the
1,023 payment allowance. Mature #625e runs: median 12.6 outputs a creature-tick (p90 ~19), so doubling steps would bind the allowance:
two limits in series (#563/#564), so the arm lifts both. A = engine.html at 3ecd84944728 (shipped); S = same with STEPX 8, PAYS 4095.
One mature restart pair of /home/user/sw601/prof, alone, one host, 1,200 s, dA then dS; read on the last 8 minutes (count and z255).
Decisions written before: late count S/A >= 1.15 with late z255 >= 0.95 -> register a decision set with BOTH rulers named up front
(count primary, deep count a guard and a co-primary bar), else stop here and record a null. Under 1.15 nothing follows whatever z255 says.

## Design result (one pair, same host 6.18.44-fc-v2641): passes the design bar
Last 8 minutes: count A 89.95M, S 112.13M (1.247x) on 0.749x the ticks; z255 76.47M against 84.23M (1.101x); mean uncapped grade 1,014
against 917; outputs 1.42x, paid 1.45x. 4-minute blocks A 21.0 35.3 42.7 44.3 45.6, S 21.7 37.0 48.3 53.4 58.7 (the gain growing).
Whole run 1.160x. Next: #626e, registered with both rulers before its first run.
