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

## Result (`out-long/ln1.jsonl`; read with `node lab/port/analyse-night.js ln1`; the chain files are not committed)
22 legs, 28,560 s of field time (7.9 hours), one field alone, the pinned engine `bcd1d16c5ab0` throughout (the engine session shipped
#516, a constant opening window, while legs 15-22 ran; this field is the engine BEFORE it). No crash, no failed boot; 27 universes
in every sample. **Union 273,656,326 distinct functions.**

| Legs | New per leg (M) | Ticks per leg (k) | New per tick | Inputs held at the end of the block |
|---|---|---|---|---|
| 1 | 11.6 | 90.5 | 128 | 12 at 6, 15 at 7 |
| 2-5 | 11.4-14.1 | 60-74 | 186-191 | 21 at 8, 6 at 9 |
| 6-9 | 12.1-14.2 | 50-55 | 227-259 | 1 at 8, 25 at 9, 1 at 10 |
| 10-15 | 12.5-14.7 | 44-52 | 266-285 | 1 at 8, 14 at 9, 12 at 10 |
| 16-22 | 10.2-12.4 | 36-44 | 266-290 | 4 at 9, 22 at 10, 1 at 11 |

**RATE HOLDS.** Legs 20-22: 277 new functions a tick (31.8 million on 114,870 ticks) against 200 in legs 4-6 (35.8 million on
179,090): 1.39x, where the rule's bar was 0.5x. The rate per tick rose through the night and has sat at 266-290 since leg 10; the
fall per leg is ticks (90k to 36k a leg) as universes widen. The mean formula size of what was new rose 25 -> 131 (an upper bound
that loosens with each input; not a clean depth series).
**CEILING DOES NOT BIND** (on this engine): no universe reached 12 inputs; one reached 11 in leg 21. The doubling opening window
(#515's addendum) is what paced widening here. Under #516's constant window the ceiling binds by 2.5 hours (the engine session's
pairs), so this night says nothing about the ceiling of today's engine.
Memory: renderer total peaked at 5.0-7.4 GB per leg, flat from leg 4. Depleted universes (under 1,000 alive) at the end: 2 of 27.
**Beside #504 (one field, ~8 hours, 272.3 million, 160-202 new a tick late, mixed engines with OPENP 50 for most of it):** two night
fields now agree that the rate per tick does not fall through a night; this one, with the lower opening bar from the start, ran
higher per tick (266-290) and reached the same union on its own clean engine.
