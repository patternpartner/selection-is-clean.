# #580 — A FRESH DEFAULT FIELD THROUGH A NIGHT ON #640's ENGINE (TASK_PUB 2), against #576 (registered before leg 1)
Asked by the engine session after #640 shipped `TASK_PUB` 2: fresh fields under it opened more slowly at 18 minutes (0 universes at seven
inputs against 1 and 6), which a 20-minute count cannot price. This is #576's design on the new engine.

- **Field.** A fresh default field (bare link, 27 universes), alone, engine pinned (`/home/user/night17/engine.html`, `e786a419cacb`,
  main `73d0db45`), `lab/port/field-night-leg.sh` (NAME=fn2, port 8962, UNION=bits, chained, legs of 1,320 s, per-minute full samples),
  20 legs. Host and engine logged per leg. Ticks counted WITHIN each leg (#576's correction; on this engine #633 makes reload loss small).
- **Reference.** #576 (`fn1`, engine `ee00cecc01af`, TASK_PUB 0, host v2771 2.10 GHz): universes at 12 inputs by leg 11 / 12 / 13 / 20 =
  6 / 11 / 16 / 23; S per tick in legs 18-20 25.4k / 25.8k / 26.0k; within-leg cumulative ticks to the end of leg 17 = 358,079 and to
  the end of leg 20 = 395,389 (`analyse-fieldnight.js fn1`).
- **Lines (each read as stated; the default is the engine session's decision):**
  1. **Collapse**, as #576: a universe under 1,000 creatures for a whole leg -> studied (law log, births, income) and reported at once.
  2. **Opening:** universes at 12 inputs at the end of leg 12. **Fewer than 6 (under half of #576's 11) = the slower opening costs at the
     horizon.** 6 or more = it does not. Also reported: legs 13 and 20 against 16 and 23.
  3. **Rate per tick at matched cumulative ticks:** #580's S per tick over the within-leg cumulative-tick window 358,079-395,389 (weighted
     by ticks inside the window), against #576's over the same window. **>= 1.00: TASK_PUB 2 holds the night's rate; <= 0.90: it costs
     late; between: inconclusive.** If #580 never reaches 395,389 cumulative ticks in 20 legs, its last three legs are compared with #576's
     legs at matched cumulative ticks instead, and said so.
- Host: a different host from #576's is expected (per tick is the comparison); any container restart is logged with `lscpu` per leg.
- **Correction before leg 1:** the first commit of this file carried unchecked window ends (344,939 and 382,249); they are the sums of
  `analyse-fieldnight.js fn1` ticks over legs 1-17 and 1-20: 358,079 and 395,389. No #580 run had started.
- **Added before leg 1 at the engine session's request (#643), reported, not a decision line:** establishment per leg (`ev.est`, `ev.estD`
  summed over universes, counted since each leg's boot), beside the count and depth. #576's per-leg establishment is the reference.
