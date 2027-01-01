# #793 (model): circuits that carry on from law to law, cut to their last 300 steps at each new one
#792 failed (3 of 6): carrying on helped for eight laws in every seed and then mostly stopped, as circuits grew to thousands of steps. Here all are cut at once when the law changes (KEEP), as #780 cuts a universe's circuits.
Design (seeds 3-5, d*.txt, `rd.py`): generations a law over laws 10-18, fresh 78 / 54 / 187, carried whole 85 / 49 / 95, cut to 100: 39 / 43 / 112, to 300: 32 / 45 / 92, to 1000: 39 / 32 / 106. KEEP=300 is taken: fewest laws given up (4, 4, 4 against fresh 7, 6, 8).

## Registered 03:36 UTC, 01 Jan 2027, before any run of seeds 21-28
Arms 0:300 and 1:0 (fresh), and 2:300 (cut, then shuffled: as much carried, no order). Generations a law, geometric means, 600 if given up.
- TRANSFER if fresh over cut is at least 1.3 over laws 2-18 in six seeds of eight, AND at least 1.3 over laws 10-18 in five of eight, AND shuffled over cut at least 1.3 over laws 2-18 in six of eight.
- TRANSFER: a design is written for the engine's circuits (a universe with a small world of its own to foresee, whose law is changed when it is answered) and tried in `ask-sim.js`.
- Otherwise closed, and no third try at laws in a row.

## Ruling, 03:44 UTC, 01 Jan 2027: CLOSED (the third part failed: 4 of 8, 6 needed)
Fresh over cut 1.48 1.89 1.61 1.41 1.99 1.98 2.15 1.75 (8 of 8); over laws 10-18 7 of 8. Shuffled over cut 1.18 1.24 1.59 1.04 1.44 1.32 1.21 1.49 (4 of 8).
Starting a new law from 300 steps of an old answer is 1.4-2.2 times as quick as starting from nothing, and much of that is there when the 300 steps are in random order: having parts to hand, not knowing something about laws. As registered there is no third try.
