# #653: TASK_PUB in a MATURE 12-INPUT field, judged on structured novelty; registered before any run (and before #652's verdict)

**Why:** #650: the late new functions of #580's night (PUB 2) sat at 0.81 of a coin-flip table's grade, #576's (PUB 0, otherwise the same
engine line) at 0.56 and rising; in node at 12 inputs (one seed, 2,500 ticks from a 12-input start) PUB was about level on both count and
structured count. #652 decides the phone world. This set decides the rest.

**Ruler:** `zLo` (new functions under half of a coin-flip table for their span; 1,904 at 12 inputs), summed over universes, last sample minus
first. S, ticks K, zQ and establishment reported beside it.

**Arms:** A = shipped engine (`../out-652/x-A.html`, TASK_PUB 2). B = TASK_PUB default 0 (`../out-652/x-B.html`).
**Runs:** copies of the mature 12-input field (`/home/user/sw601/prof`, PORT 8962, UNION=bits), default hash, 1,300 s, EVERY 60, alone, one
per launch, pairs on one host: A1 B1, B2 A2, A3 B3. A pair split by a container restart is rerun.

**Decision:**
- zLo B/A >= 1.2 in EACH pair -> TASK_PUB defaults to 0 everywhere.
- zLo B/A <= 0.83 in EACH pair -> TASK_PUB stays 2 at 10+ inputs (whatever #652 decides below 10).
- Otherwise -> no change at 12 inputs beyond #652's verdict; recorded as unresolved at this horizon.

## RESULT: zLo B/A 0.764, 0.834, 0.759 -> "otherwise": NO CHANGE at 12 inputs (TASK_PUB stays 2 there)
| pair | zLo A / B | zLo B/A | S B/A | ticks B/A |
|---|---|---|---|---|
| 1 (A1 B1) | 205.5M / 157.1M | 0.764 | 0.725 | 0.969 |
| 2 (B2 A2) | 197.8M / 165.0M | 0.834 | 0.785 | 0.942 |
| 3 (A3 B3) | 209.7M / 159.2M | 0.759 | 0.786 | 1.020 |
One host for all six. PUB is ahead on both rulers in every pair, but pair 2 misses the registered 0.83 line by 0.004, so by the rule this is
"otherwise": no change beyond #652. These restarts sit at 0.21-0.25 of noise (83-88% of what is new is structured), far from #580's late
0.81; the late regime is the measuring session's #582 (a 12-input night reading zLo per leg).
