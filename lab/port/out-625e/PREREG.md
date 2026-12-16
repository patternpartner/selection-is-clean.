# #625e: TASK_LOOPRD judged on the DEEP count, a new experiment registered after #625d failed on the count (before any of its runs)

Why: in #625d's design pair and both of its pairs the late count was level (1.10, 1.049, 0.968) while the late count of new functions at
uncapped grade >= 255 (z255) rose 1.36, 1.302, 1.276; node's mean grade 253 against 187. #402 made depth the second ruler; CLAUDE.md:
guard depth with a COUNT, not a mean. Here depth is the PRIMARY measure and the count is the guard. Written second, after the count failed.
Same engines (e625 x-A, x-R), same within-host pair design, 1,500 s mature restarts, same late window (t >= 900 s to the final sample),
all runs NEW: P1 = kA1 then kR1, P2 = kR2 then kA2, P3 = kA3 then kR3; #long (1,200 s, whole-run F): Q1 = mA1 then mR1, Q2 = mR2 then mA2.
SHIP TASK_LOOPRD 1 only if ALL of: (1) every mature pair's late z255 ratio R/A > 1.00 and their geometric mean >= 1.15; (2) the mean late
COUNT ratio >= 0.95; (3) #long (mR1 + mR2) / (mA1 + mA2) >= 0.95. Otherwise defaults stay.
