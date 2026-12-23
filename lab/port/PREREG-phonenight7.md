# #586: the phone world through a night on the building ruler (`TASK_BPROBE` on), registered before leg 1

Proposed by the engine session (#671). Its ruler counts, for each new function of span 6 or more, how many of its two top-input halves
are in a sampled record (1 key in 256) of what the world has paid. The record is per load and not saved, so each reading is one leg.
The estimate is `bdH*256/(2*bdN)` for deep new functions (under a quarter of noise) and `bH*256/(2*bN)` for all of them. It was
calibrated against an exact probe: 0.279 against 0.287.

**What it measures and what it does not.** It counts COFACTOR reuse: a half of the new table that was itself paid. It does not count
building by NAND of words read off neighbours, which is what #391 found behind 91-97% of new functions. So the night reads cofactor
reuse, not building in general.

- **World.** The phone world (`#long`, 3 universes, 8 inputs) on main `9ec161a4`'s engine (sha1 `1a8e320d1008`, git hash-object
  `e03d20c2b36c`; `TASK_ZREFUSE` 50 since #584). The one change is the ruler's default flipped on: `/home/user/pbp/engine.html`, sha1
  `77736f38414a`. The ruler is world-identical on and off (the engine session's digests). One fresh field, alone on the machine,
  run with `phone-night-leg.sh` (NAME=pbp, CPU=0,1, port 8971, DEVMEM=4, JANK=1), 20 chained legs of 1,320 s. The host is logged per
  leg; on a host change the lines are read per tick.
- **Line 1: the deep-half share, legs 18-20 pooled (sum bdH*256 / sum 2*bdN) against legs 3-5 pooled.** (Legs 1-2 are the opening and
  the world's first hour.)
  - Above 1.1x: cofactor reuse ACCUMULATES over a night.
  - 0.9 to 1.1x: it HOLDS.
  - Below 0.9x: it FALLS.
  Each outcome is recorded as the first horizon reading of this ruler. No engine default depends on it. It decides what the record says
  about compounding: #667 holds that deep novelty builds on deep halves (95-97%), and only a night says whether that grows.
- **Reported:** the all-functions share per leg, `bdN` per leg (if under about 2,000 sampled deep functions a leg, the share is noisy
  and is said to be), zQ, zLo and S per leg and per tick, inputs held, establishment.
- **Guards (the world the share is read on):**
  - zQ per tick in legs 18-20 at least 0.5x legs 3-5. Under it, the share is read on a world losing its structure, and is reported as
    such.
  - All 3 universes at 8 inputs by leg 2.
  - Collapse: a universe under 500 creatures at a leg's final read, with its slot-14 law trial read before anything is put down to the
    rule.
- **Analysis:** `node lab/port/an-586night.js pbp`.
- **Amended after leg 6 (the engine session's caution; the rule is unchanged, this is a REPORTED line):** the ruler's record is per load,
  so it grows with what a leg finds, and a leg that finds fewer functions recognises fewer halves whatever the world does. New
  functions per leg fell over legs 2-6 (440M to 344M) while the share fell (0.210 to 0.163). The per-minute samples under `JANK=1` carry
  only ticks and population, not the counters, so the share cannot be read at a matched record size within a leg. Beside line 1 the
  write-up reports the share against each leg's `bN` across all legs (a fit of share on log bN), and line 1 read only between legs of
  similar `bN`. A fall that the fit explains by `bN` is read as a shorter memory, not as less reuse.
