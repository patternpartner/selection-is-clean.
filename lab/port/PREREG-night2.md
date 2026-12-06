# #551 — a second field through a night, on today's engine (registered before leg 1)

**Why:** the artwork's longest measurement, #504 (272 million distinct functions in about eight hours, the rate per tick never
falling), is one field, and it ran on engines that changed under it (#500-#503 fixes, and `TASK_OPENP` 50 for most of it). The night
claim should rest on two fields. Since #504 the lower opening bar shipped (#507, confirmed from a field's start by #550), so a field
now widens faster and may meet the machine's input ceiling (`TASK_NMAX` 12): the engine session asked for that ceiling to be watched.

**Design:** one field alone on this machine (alone and in a pair are different arrangements, #404), the default field, the shipped
engine pinned as a frozen copy (sha1 `bcd1d16c5ab0`, repo `869c2361`), chained legs of 1,300 s (`lab/port/night-leg.sh`: memory
logged, a `.done` per leg). Target 22 legs (about 8 hours of field time). Read with `lab/port/analyse-night.js`.

**Measure, per leg:** new distinct functions (union growth), ticks, new per tick, mean formula size of what is new, inputs held
(`OPEN.n`), universes at 12 inputs and the field time the first reached 12, renderer memory.

**What each outcome decides:**
- **RATE HOLDS** (the last three legs' new functions PER TICK at least half of legs 4-6's): the night claim rests on two fields
  and nothing is aimed at the long horizon next. **RATE FALLS** (under half): the next engine work is aimed at what decays, judged
  on long runs, and I tell the engine session at once.
- **CEILING BINDS** if at least 9 of 27 universes hold 12 inputs for at least two hours of field time (eight legs) before the end:
  I tell the engine session, which has said it will then test a higher ceiling. Fewer: the ceiling is not the night's limit on this
  evidence, and a higher ceiling is not tested on my account.
- A field that crashes or loses more than two universes on a reload for two legs running is reported as such; the legs before stand.
