# #493 — today's world over 150 minutes, one field alone (written before leg 1 finished)

**Why:** every change since #477 (#484 working memory, #485 32 payments) was judged at 20 minutes. The artwork's claim is that
novelty keeps arriving; the last measurement past 30 minutes of the shipped world is #477's (3.05x the session's start world at 140
minutes, before #484). **One field alone on the machine** (`long-field.sh`, `NAME=lf493`), six legs of 25 minutes, each reloading the
last. Compared only with itself (alone and in a pair are different arrangements, #404).

**Measure:** new distinct functions per 25-minute leg (the union grows by), the size-17+ count of what is new, and inputs held.
**What each outcome decides:**
- **Rate holds** (the sixth leg finds at least half the second leg's new functions): the claim stands for today's world at 150
  minutes; nothing in the engine is aimed at the long horizon next; the next work stays on the 20-minute design.
- **Rate falls** (the sixth leg under half the second): the next engine change is aimed at what decays (pools, the ground, opening),
  and judged on a long pair, not at 20 minutes.
- In either case the size-17+ share of what is new says whether the world is going deeper or wider.

## Result (`out-long/lf493.jsonl`; the chain files are not committed)
| Field minutes | New functions | Ticks | Per tick | Mean size of new | Share size 17+ |
|---|---|---|---|---|---|
| 0-25 | 10,751,549 | 102,290 | 105 | 21.6 | 0.72 |
| 25-50 | 10,435,523 | 88,406 | 118 | 25.1 | 0.87 |
| 50-75 | 8,388,456 | 72,420 | 116 | 27.3 | 0.89 |
| 75-100 | 7,795,896 | 73,613 | 106 | 30.2 | 0.84 |
| 100-116 | 5,417,085 | 46,887 | 116 | | |
| 116-132 | 4,871,812 | 43,709 | 111 | (33.9 over both) | (0.88) |
47.1 million distinct functions by about 132 minutes of field time. **RATE HOLDS by the registered rule** (no sixth leg ran; the last
two partial legs run at 7.6-8.5 million per 25 minutes, about 0.75 of the second leg, not under half). **Per tick the rate does not
fall at all (105-118)**: the fall per leg is ticks (102k to 72-74k), with the rig's read time rising 1 -> 21 s a sample beside it.
Three things went wrong, recorded: the 100-minute reload restored only 8 of 27 universes (#494, fixed); the last two legs ended with
the page crashed about 16 minutes in, at a union of 42-47 million, twice (the rig's full-record read each minute is the suspect);
and the first of those wrote no chain, so the second re-ran from the 100-minute union (its new-function count is recomputed above
from the cumulative union, not from its own `D`).

## Continuation after #500 (written before leg 7)
The same field continues from 132 minutes in chained legs of 1,300 s on #500's engine, memory logged (`memwatch.sh`, `lf493-legN.mem`).
- A page crash within three legs: the record's place in every save is what limits a long field, and the next work is persistence that
  writes the record incrementally (the world unchanged).
- Three legs without a crash and with a stable memory floor: a night-long field is viable, and it is the next measurement.
