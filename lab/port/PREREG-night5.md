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
