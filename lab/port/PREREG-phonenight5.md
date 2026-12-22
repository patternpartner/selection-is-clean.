# #581 — THE PHONE WORLD THROUGH A NIGHT ON #640's ENGINE, per real minute (registered before leg 1)
Asked by the engine session after #647 (from #580's field: per real minute a field at the 12-input ceiling is flat at 16-19M a minute while
per tick rises, because ticks slow as programs lengthen). Question: does the phone world (`#long`, 3 universes, 8-input ceiling) also go
flat per real minute at its ceiling, and when?

- **Field.** A fresh `#long` field, emulated as #571-#574 (`lab/port/phone-night-leg.sh`: 2 cores, DEVMEM=4, JANK=1, port 8971, UNION=bits,
  chained legs of 1,320 s, reloaded each leg), engine pinned in `/home/user/pnight5/engine.html` (`e786a419cacb`, main `100fbccf`),
  NAME=pn5, 20 legs, alone, one host (logged per leg).
- **Measure.** Per leg: S (new to each universe this leg, summed), S per real minute (S / 22), ticks within the leg, S per tick, inputs held,
  establishment (`ev.est`, `ev.estD`), paid per creature-epoch and dropped words over the allowance, memory, universes restored at each reload.
- **Reading.** Let C be the first leg at whose end all 3 universes hold 8 inputs. Over the legs from C+1 to 20:
  - **FLAT:** a least-squares slope of S per real minute within +-1% of its mean per leg -> the phone world is paced by its ceiling the way the
    12-input field is (#647); recorded, no change.
  - **RISING:** slope above +1% a leg -> the phone world keeps gaining per real minute at its ceiling; recorded, no change.
  - **FALLING:** slope below -1% a leg -> the phone world loses per real minute at its ceiling; reported at once to the engine session as a
    design question (what costs time late on a phone).
  - If C is never reached, or fewer than 5 legs follow it, the reading is INCONCLUSIVE and said so.
- **Collapse** (as #576): a universe under 1,000 creatures for a whole leg is studied and reported at once.
- Earlier phone nights (#571-#574) ran other engines and hosts; they are context, not a reference line.
- **Added during leg 5 at the engine session's request (#650), reported, not a decision line:** per leg the uncapped grade of new functions
  (zSum/zN) and its share of a random 8-input table's grade (234), `lab/port/z-phonenight.js`. #650 predicted ~0.85-0.9 of noise.

## Result (20 legs, one host v3140, engine e786a419cacb)
C = 1 (all 3 universes at 8 inputs by the end of leg 1). S per real minute, legs 2-20: 9.8 9.1 9.1 8.8 10.0 11.0 12.4 13.7 14.6 17.9 17.9
17.2 15.3 15.4 17.5 15.9 16.2 16.5 17.3 (M). Least-squares slope +0.515 M a minute per leg = **+3.68% of the mean (13.97) a leg -> RISING**
by the registered rule. The shape is a rise from leg 5 to leg 11 (8.8 -> 17.9) and then a plateau: legs 11-20 alone average 16.7 with a
slope of -0.59% a leg (inside the flat band). Reported beside: no collapse; 19 of 19 reloads restored 3 of 3; mean uncapped grade of what is
new 0.86-0.90 of a random 8-input table from leg 2 on (#650's prediction 0.85-0.9); establishment 7-434 a leg in bursts; memory peak 2.2 GB.
Rig fault found and fixed mid-run: `field-rate.js` read lifetime counts as `|0` and wrapped past 2^31 (u1 at leg 17); the analysis unwraps.
