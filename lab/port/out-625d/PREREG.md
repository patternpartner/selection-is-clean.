# #625 decision set: TASK_LOOPRD 1, registered before the first decision run

Design (out-625/, one mature-restart pair, one host, 1,200 s): last 8 minutes A 75.9M, R 83.5M (1.10x) on 0.875x the ticks; z255 in that
window 51.5M against 70.1M (1.36x); 4-minute blocks A 19,32,36,39,37 and R 17,32,37,40,44 (the gain growing). Whole run 1.03x.
Node (out-625/node-*): 1.78x and 1.71x seen on 1.28-1.30x the wall time; mean grade 253 against 187. The design runs do not count.
Engines frozen in scratch (e625): A = engine.html at this commit (TASK_LOOPRD 0, the shipped #623 world); R = the same with TASK_LOOPRD
default 1 (x-R.patch). Because the gain grows, runs are 1,500 s (the longest that fits a job) and the measure is the LAST 10 MINUTES
(from the sample at t >= 900 s to the final one).
Within-host PAIRS, back to back, alone (#622's amendment-2 design; a pair split by a host change is discarded and rerun):
mature restarts of /home/user/sw601/prof: P1 = gA1 then gR1, P2 = gR2 then gA2, P3 = gA3 then gR3; fresh #long fields (1,200 s, whole
run F): Q1 = hA1 then hR1, Q2 = hR2 then hA2.
SHIP TASK_LOOPRD 1 only if ALL of: (1) every mature pair's late count ratio R/A > 1.00 and their geometric mean >= 1.10; (2) mean late
z255 ratio >= 0.90; (3) #long (hR1 + hR2) / (hA1 + hA2) >= 0.95. Otherwise defaults stay.

## Result: FAILED (stopped after two pairs: no later outcome could pass rule 1)
P1 late count 95.8 / 100.5M (1.049), z255 1.302, late ticks 0.845; P2 103.9 / 100.6M (0.968), z255 1.276, late ticks 0.729. One pair
under 1: defaults stay. The deep count rose in every run (design 1.36, then 1.30, 1.28) with the count level: LOOPRD finds as many, deeper.
