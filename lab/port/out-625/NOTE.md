# #625 design pair (not a decision): TASK_LOOPRD 1 (a loop's READ turns one sector per pass)
Engine A = engine.html with TASK_LOOPRD 0 (the shipped #623 world, byte-identical: fb9d2584 / 0ec9c006 / 890d4a95 / 19a9b957);
R = the same with TASK_LOOPRD 1. Mature restart of /home/user/sw601/prof, alone, 1,200 s, dA then dR, one host; read on the last 8 minutes.
Why (#624): a loop run longer repeats itself (new per output 0.248 -> 0.202 at STEPX 8): every pass reads the same neighbour.
Node (out-625/node-*, 12-input fresh, 3,000 ticks): seen 1.78x and 1.71x on 1.28x and 1.30x the wall time; all-12-input functions 1.14x and
1.69x; mean grade 253 against 187-188.
