# #623e: TASK_LOOP judged on the LATE rate, a new experiment registered after #623d failed (before any of its runs)

Why: in the design pair and in every #623d pair, LOOP's new functions per 4 minutes ROSE through the run (pA flat at 31-34M; pL to 43M
in P1/P2) while its ticks fell (loops spreading make ticks dearer). A 20-minute total mixes the spread with the rate once spread; the
artwork's claim is about hours. Seen on #623d (design data, not deciding; check-on-623d.js): last-8-minute new L/A 1.243, 1.291, 1.042; z255 1.215, 1.162, 0.940.
Same engines (e623 x-A, x-L), same within-host back-to-back pair design and host rule as #623d, NEW runs: mature restarts P1 = eA1 then
eL1, P2 = eL2 then eA2, P3 = eA3 then eL3; #long Q1 = fA1 then fL1, Q2 = fL2 then fA2; 1,200 s each, alone.
Measure: the world's own new functions (sum n - boot) between the sample at t = 720 s and the final sample (the last 8 minutes);
depth: z255 over the same window. #long: distinct functions F at the final sample (whole run, as #623d).
SHIP TASK_LOOP 1 only if ALL of: (1) every mature pair's late ratio L/A > 1.00 and their geometric mean >= 1.15; (2) the mean of the
pairs' late z255 ratios >= 0.90; (3) #long (fL1 + fL2) / (fA1 + fA2) >= 0.95. Otherwise defaults stay.
Not measured: past 20 minutes; a night.

## Result: SHIP
Late new L/A 1.337, 1.241, 1.309 (geometric mean 1.295), late z255 1.261, 1.159, 1.268 (mean 1.229), late ticks 0.85, 0.77, 0.88;
whole-run totals 1.207, 1.138, 1.252. #long F 35.79 / 39.24M (1.096), 36.76 / 42.39M (1.153); sum 1.125. All one host (v2641, 2.30GHz).
