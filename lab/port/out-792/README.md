# #792 (model): do circuits that have learned laws learn the next one sooner?
`bench/foresee.c SEQ=18`: eighteen one-line worlds, no two alike by mirror or negative, in an order drawn by the seed. Circuits are paid for bits told about a cell two moments ahead, seeing every second cell of the last four moments. A law is answered when the best tells four fifths of all there is to tell on cases never seen, or given up after 600 generations. Then the next law.
Three lines of each seed, same laws, same order, same cases: CARRIED (FRESH=0) goes on with the circuits it has; FRESH (1) starts each law from eight random steps; SHUFFLED (2) carries its circuits with their steps in random order (as long, made of the same, no order).
Design, seeds 1 and 2 (d*.txt): carried sooner than fresh, shuffled the slowest of all.

## Registered 03:11 UTC, 01 Jan 2027, before any run of seeds 11-16
CAP=8000 for all arms, SEQ=18 AHEAD=2 TO=600. For each seed the geometric mean over laws 2-18 of generations taken (600 if given up).
- TRANSFER: fresh over carried at least 1.3 in five seeds of six, AND shuffled over carried at least 1.3 in five of six.
- GROWS: fresh over carried over laws 10-18 greater than over laws 2-9 in five of six.
What follows: TRANSFER, then a design for the engine is written (a universe that sets its organisms laws of their own making to foresee) and tried in circuits alone. No TRANSFER: closed, nothing built. GROWS decides only what may be said: without it, "what was learned helps", never "they get better and better at learning".

## Ruling, 03:27 UTC, 01 Jan 2027: NO TRANSFER (3 of 6; 5 needed), does not grow (1 of 6)
Fresh over carried 1.37 1.29 1.23 0.96 2.92 1.62; shuffled over carried 1.6-3.6 in all six. Laws 2-9: 1.88 1.70 1.31 1.62 2.46 1.99, all six above 1.3. Laws 10-18: 1.03 1.01 1.16 0.61 3.40 1.34. What was learned helps for the first eight laws and then mostly stops helping, as the circuits grow to thousands of steps.
One follow-up, a new experiment (#793): at every new law all circuits are cut to their last KEEP steps at once, as #780 cuts a universe's. Designed on seeds 3-5.
