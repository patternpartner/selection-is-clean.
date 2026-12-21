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
