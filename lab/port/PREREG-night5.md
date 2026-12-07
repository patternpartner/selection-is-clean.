# #554 — an instrumented night (#527): what happens at a collapse, and why a collapsed universe does not regrow (registered before leg 1)

**Why:** #553 found the field's late loss is universes that halve in two to three minutes at the 12-input ceiling and never regrow
(#553b-c), with income intact through the fall and survivors paid as well as healthy universes per creature-tick (#553d). The field
samples had no births or deaths. #527 (engine session; instrument only, digest unchanged) adds per-universe life counters to `seen()`,
written by `field-rate.js` as slot column 13, cumulative since boot: b births, dP starvation deaths (store fails upkeep), dA age, dE
escape, pN predation events, pD store drained by predators, sM mean store of the living, al alive.

**Design:** the same arrangement as #553: one fresh field alone, default field, pinned engine sha1 `7eb9d4f8d72d` (main `ca17e558`, #527c: births counted where a creature is made, plus bR refused births; after two false starts, `fed82f4f29ec` (dP/dA reset every window) and `b43047c269b9` (births undercounted about tenfold, caught by the balance check), each stopped at 2-3 minutes and discarded),
22 legs of 1,300 s (`night-leg.sh`, `NAME=ln6 FZ=/home/user/night4`). This container moved host after #553 (kernel 6.18.44-fc-v1252
then, v1300 now), so this night's rates are not pooled with #550-#553. Read with `analyse-night.js ln6` (`LIFE=1`: per universe that
falls under 1,000 alive, per minute from 10 minutes before the fall to 3 legs after, the per-minute differences of b, dP, dA, dE, pN,
pD, and sM; and the same rates per creature for the healthy universes in the same minutes).

**Readings (the engine session's, registered here before leg 1), per collapse:**
- **(i) PREDATOR OUTBREAK** if pN or pD per minute at or in the minute before the fall is at least 3x its mean over the preceding ten
  minutes: the engine session designs against predation.
- **(ii) COHORT DEATH** if dA or dE per minute at the fall is at least 3x its preceding mean with pN/pD not spiking: mass ageing or escape.
- **(iii) STARVATION** if dP spikes (3x) at the fall with neither of the above.
- **REGROWTH BLOCKED BY BIRTHS** if, over the three legs after the fall, births per creature-minute are under half the healthy
  universes' in the same minutes while sM is at least 0.75x theirs: a birth block, not food.
- **Sanity row, before the night counts:** over the first two samples, b - (dP+dA+dE) must equal the change in al for every
  universe (within 2% or 5 creatures); if not, the night stops.
- bR (refused births) per creature-minute is reported beside births in the regrowth reading.
- **NONE FITS:** said so, with the per-minute table.
A verdict about the mechanism needs at least two collapses of the same kind. With one, or none, the night is reported as such and a
second instrumented night is the next run. The field-wide rate is reported as in #553 (legs 20-22 against legs 4-6) for continuity,
with no rule attached.

## Result (`out-long/ln6.jsonl`; `analyse-night.js ln6`, `LIFE=1`, `EV=1`)
22 legs, 28,560 s of field time (7.9 hours), one field alone, pinned `7eb9d4f8d72d`; balance row 27/27 at the start; 27 universes in
every sample; all at 12 inputs from leg 4 (first at 42 minutes). **Union 323,144,136** (#553: 444.9 million; one field each).

**Collapses (two; the rule needed two):**
| | L1_5 | L2_4 |
|---|---|---|
| Fell (first under 1,000) | t 11,000 s, leg 9 | t 24,360 s, leg 19 |
| Births per minute through the fall | 351, 168, **7, 5, 0, 4** | 368, 188, **2, 2** |
| Age deaths (x the preceding mean) | about 1.7x | about 1.5x |
| Predation in the 10 minutes before | fell from 85-142/min to 0 | 0 throughout |
| Starvation deaths | 0-30/min | 11-45/min |
| Mean store at the fall | 3.65-3.76 (healthy 3.31-3.35) | 1.2-1.4 before (healthy 2.9), rising to 3.5 after |
| After: births per creature-tick vs healthy (3 legs) | 0.84x | 1.17x |
| After: mean store vs healthy | 0.98x | 1.34x |
| Alive at the end | 1,099 | 1,125 |

**By the registered readings: NONE FITS, twice.** (i) No predator outbreak (predation was absent or falling). (ii) No cohort death: age
deaths rose 1.5-1.7x, under the 3x bar. (iii) No starvation spike. **Regrowth is NOT blocked by births** over the three legs after
(0.84x and 1.17x of healthy, store normal). **What both falls actually show is a birth STOP of two to four minutes** (births to
near zero while age deaths run on at their usual rate), after which births return in bursts (hundreds in one minute, near zero in the
next) and the population partly regrows (to about 1,100 of 1,700). My registered readings looked for a DEATH spike; the event is
an absence of births, which none of them named. This fits the engine session's frozen birth-price trial (#528) in shape, but this
night's shell has no law column, so it is not shown.

**Field-wide rate: RATE FALLS** (the first night of mine to): legs 20-22 at 194.5 new a tick against 446.2 in legs 4-6, **0.436x**
(bar 0.5x). It is not the collapses: the healthy 25 universes' own finds per tick fell 525 -> 230 (median 526 -> 170-190) while full.
Beside it, the share of outputs that are COPIES of a word read this epoch rose 0.14 -> 0.31, trivial 0.10 -> 0.21, paid 0.53 -> 0.31,
and kept rising to the end (#553: copies plateaued at 0.21-0.23 from leg 10 and the healthy rate held). The engine session's reading of
this (#529-#530): births go to the oldest in array order once the array is full and stores overflow, so copiers are not out-reproduced,
and a rising copy share may be neighbourhoods converging on near-clones rather than idle programs.
Memory: peaks 5.3-8.7 GB, no trend after leg 4.
