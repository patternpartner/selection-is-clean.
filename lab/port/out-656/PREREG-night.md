# #656 night pair PREREG (run by the measuring session after #582; its number from #550-#599)

Committed before the first decision leg.

Question: over a night of the phone world (`#long`, 8 inputs, PUB 0), does refusing pay to functions graded at or above half of a
coin-flip table's grade (TASK_ZREFUSE 50) keep the world finding DEEP-structured new functions, where today's world drifts to coin
flips (#583: structured per leg 125.4, 34.6, 10.7, 10.3, 9.5M; grade 0.44 -> 0.87 of noise)?

Arms, fresh fields, run AT ONCE on one host (phone-night-leg.sh, CPU=0,1 and CPU=2,3, ~2.2 GB each), 20 chained legs, same leg length:
- A = the shipped engine (`x-A.html` = main's engine.html at 81729642, git a85a1ba19ecf / sha1 f347a11a121f);
- B = the same with default TASK_ZREFUSE 50 (`x-B.html`).
Rulers per leg, summed over universes: zQ (new functions under a QUARTER of noise: the rule refuses at half, so it does not select on this
line directly), zLo, count S, ticks K, inputs held, alive.

Rule (legs 18-20 pooled):
- Primary: zQ B/A >= 1.5 BOTH per tick and per real minute.
- Guards: count S B/A >= 0.8 per real minute; every universe in both arms at 8 inputs by leg 2; no collapse (a universe under 500
  creatures for a whole leg).
- All hold: SHIP TASK_ZREFUSE 50 for the phone world (TASK_NMAX <= 9). Desktop worlds are a separate question (#657).
- Otherwise: no change; report the per-leg curves.
Free check: #583 is an A of the same world on the same engine family (8-input digest unchanged); the concurrent A's ticks and zQ
should sit near it.

Design evidence (node, 3 seeds, 10,000 ticks; out-656/DESIGN.md): base decays on 3 of 3, B holds; late zQ 6.9x and 67x. Design pair
here (chained #long, both arms at once): leg 1 zQ 32.4 / 101.2M, leg 2 6.9 / 98.8M, count 242/282 and 269/277M.
