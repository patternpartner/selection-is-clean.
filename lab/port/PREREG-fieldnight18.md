# #582 — A FRESH DEFAULT FIELD THROUGH A NIGHT, read on STRUCTURED novelty per real hour (registered before leg 1)
Asked by the engine session after #650-#653: at 12 inputs `TASK_PUB` stays 2 (#653: PUB 0 had 0.76-0.83x the structured new functions in
mature restarts), but those restarts sit at 0.21-0.25 of noise while #580's night drifted to 0.81 by leg 12. Question only a night answers:
does the count of STRUCTURED new functions per real hour fall late at 12 inputs?

- **Field.** #580's design: a fresh default field (27 universes), alone, engine pinned (`/home/user/night18/engine.html`, `da9adee5d5e9`,
  main `5970d41f`; at 12 inputs byte-identical to #580's `e786a419cacb`, digest `2d79dabd`), `lab/port/field-night-leg.sh` NAME=fn3,
  port 8962, 20 chained legs of 1,320 s, one host (logged per leg), ticks within each leg. The rig is `field-rate.js` after the 2^31 fix.
- **Measure, per leg** (sums over universes of each leg's `ev`, since that leg's boot): S; zLo (new functions graded under half of a random
  table's grade for their span; sampled 1 in 8 as zSum is); zQ; zN; zSum (mean uncapped grade zSum/zN); establishment. Per real hour =
  per leg x 60/22.
- **Line 1 (the decision):** zLo per real hour in legs 18-20 against legs 4-6 of the same night. **Below 0.5x while S per real hour holds
  (legs 18-20 at >= 0.8x legs 4-6): the 12-input count is drifting to noise, and the engine session's next step is a PUB 0 night pair at
  12 inputs.** 0.5x or more: no such step. S per hour under 0.8x as well: reported as a general slowdown, not this finding.
- **Line 2 (reported):** S per tick against #580 at matched cumulative ticks (`match-fieldnight.js fn3 fn2`): the same world on another
  day, so a replicate's spread, not a test.
- **Collapse** as #576/#580: a universe under 1,000 creatures for a whole leg is studied and reported at once.
- **Amended before leg 1 (#655 shipped while #582 waited):** engine pinned is `f347a11a121f` (main `81729642`; `a85a1ba19ecf` is the same file's git hash-object, the engine session's convention; it carries #656's `TASK_ZREFUSE`, off and byte-identical; `TASK_PUBN` 11: `TASK_PUB`
  acts only once a universe holds 12 inputs; earlier legs run PUB 0), pinned in `/home/user/night18/engine.html`. Same registered lines.
  Added at the engine session's request, reported: zLo and zQ per leg against the night's own legs 1-3, because the switch to PUB happens
  inside the night (each universe's 12th input), so legs 4-6 straddle it. Line 1 stays as registered (legs 18-20 against legs 4-6).
