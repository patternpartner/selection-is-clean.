# #623 decision set: TASK_LOOP 1, registered before the first decision run

Design (out-623/, one pair on a mature restart, same host, Xeon 2.30GHz v2641): A 154.1M new, z255 109.0M, 49,516 ticks; LOOP 181.1M
(1.175x), z255 122.0M (1.12x), 43,683 ticks (0.88x); the gain grew through the run (last 4-minute blocks 40M and 44M against 32-33M).
Node (out-623/node-*): 12-input fresh worlds at 3,000 ticks 2.82x and 2.07x the functions seen on 1.69x and 1.60x the wall time; functions on
all 12 inputs 0.78x and 1.07x (shallower), which is why depth is guarded by a COUNT below. The design runs do not count.
Engines frozen in the scratch dir (e623): A = engine.html at this commit (TASK_LOOP 0: the shipped world, digests 51765b15 / 8179ceb8 /
19a9b957); L = the same with TASK_LOOP default 1 (one token; lab/port/out-623d/x-L.patch).
Within-host PAIRS, back to back, each run alone, 1,200 s (#622's amendment 2 design; a pair split by a host change is discarded and rerun):
mature restarts of /home/user/sw601/prof (port 8962): P1 = pA1 then pL1, P2 = pL2 then pA2, P3 = pA3 then pL3; fresh #long fields:
Q1 = qA1 then qL1, Q2 = qL2 then qA2.
Measures: the world's own count sum (n - boot) and the uncapped grade's count at >= 255 (z255 deltas); #long: distinct functions F.
SHIP (TASK_LOOP 1 as the default under TASKS) only if ALL of:
1. every mature pair's count ratio L/A > 1.00, and their geometric mean >= 1.10;
2. the mean of the pairs' z255 ratios >= 0.90;
3. #long: (qL1 F + qL2 F) / (qA1 F + qA2 F) >= 0.95.
Otherwise defaults stay. Not measured: fresh default fields, a night (the gain grew within 20 minutes; whether it keeps growing is open).
