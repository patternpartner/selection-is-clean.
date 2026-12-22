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

## Result (all 20 legs, one host: v3140, 2.30 GHz; #576 ran on v2771, 2.10 GHz)
1. **Collapse: none** (no universe under 1,000 in any leg).
2. **Opening: does not cost.** At the end of leg 12, 27 of 27 universes at 12 inputs (registered: fewer than 6 costs; #576 had 11). Slower
   in legs 1-3 (leg 1: 6:22 7:5 against 6:16 7:11), level by leg 5, ahead from leg 7.
3. **Rate: HOLDS, by the registered fallback.** #580 reached 315,613 cumulative within-leg ticks, short of the 358,079-395,389 window, so its
   last three legs (cumulative 282,513-315,613) were compared with #576 over the same ticks (`match-fieldnight.js`): 34,456 against 18,211
   new a tick, **1.892** (>= 1.00). Different hosts: read the size loosely, not the direction.
- Reported beside them: per REAL MINUTE #580 is flat at 16-19M a minute from leg 7 to 20 (#576 12-15M on the slower host); the per-tick rise
  is ticks slowing (#647). Establishment 9-192 a leg in legs 1-13 (#576 539-11,837), then 110-504 in legs 13-20 with more deep ones than #576
  (82-425 against 77-407). Paid per creature-epoch rose to 3,140 of 4,095 by leg 20, new words dropped over the allowance 0.8% of outputs.
