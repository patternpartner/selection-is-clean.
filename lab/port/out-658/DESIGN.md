# #658 design pair: the value rule (TASK_ZREFUSE 50) in a fresh DESKTOP field

#656: in the phone world (8 inputs) refusing pay at half of noise holds structured finds where the shipped world decays (design pair:
deep 100M a leg against 1.3M by leg 4). #657: at 12 inputs in node it holds where the base decays (2 of 3 seeds). A fresh desktop field
(27 universes, PUB 0 below 12 since #655) spends its first hours at 6-11 inputs, where pay sits above (<= 8 inputs) or near (9) noise.
One chained design pair, both arms at once on separate core pairs (2 cores each), fresh default fields, 4 legs of 21 minutes, engines
out-656/x-A.html (shipped) and x-B.html (TASK_ZREFUSE 50). Read per leg: zQ, zLo, count, ticks, inputs held, alive.
- B's zQ >= 1.5x in legs 3-4 with count >= 0.8x and inputs held not behind: register a desktop set (fresh fields, alone, 3 pairs) on zQ.
- B behind on count or opening: the rule is a phone-world rule; record it.
- Level: nothing to test at this horizon; record it.

## v1 abandoned after leg 1 (kept in `v1/`)
Two 27-universe fields at once on two cores each barely tick: after 21 minutes every universe in both arms was still at 5 inputs
(about 780 ticks each), where the rule does not act (it starts past five). The design could not reach the regime it asks about.
v2: one arm at a time, alone on all four cores, chained per arm, order A1 B1 B2 A2 A3 B3 B4 A4 (fresh profiles).

## v2 RESULT (one design pair, fresh default fields, each leg alone on 4 cores, 21 minutes a leg, one host 6.18.44-fc-v4990 2.10 GHz)

| leg | count A / B (B/A) | structured zLo A / B | deep zQ A / B (B/A) | ticks A / B | inputs held (mode) A / B |
|---|---|---|---|---|---|
| 1 | 135.0 / 147.3M (1.09) | 20.9 / 32.5M | 2.0 / 4.8M (2.4) | 38.6k / 39.3k | 6 / 6 |
| 2 | 296.6 / 199.1M (0.67) | 84.3 / 195.2M | 14.0 / 45.1M (3.2) | 66.8k / 69.7k | 7 / 7 |
| 3 | 316.9 / 287.3M (0.91) | 98.7 / 287.6M | 24.8 / 100.9M (4.1) | 87.4k / 93.2k | 8 / 8-9 |
| 4 | 271.2 / 325.8M (1.20) | 91.2 / 325.8M | 29.8 / 135.7M (4.6) | 106.4k / 114.4k | 8 / 8-9 (one 10) |

The shipped desktop world does not decay into coin flips the way the phone world does (A's structured share 0.16, 0.28, 0.31, 0.34:
rising), but it holds about a third. Under the rule everything new is structured from leg 2, the deep count per leg is 4.1-4.6x and
growing, the count dipped in leg 2 (0.67) and is ahead by leg 4 (1.20), and B opens slightly faster. No universe under 1,500.
By the design's table: a desktop set on zQ (`PREREG-set.md`).
