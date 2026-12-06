# #552 — a night field on today's engine (#516 constant opening window, #517 faster wide tick): when does the 12-input ceiling bind, and do universes at 12 keep finding? (registered before leg 1)

**Why:** #551's night ran the engine before #516; its universes never reached the 12-input ceiling. Under #516's constant opening
window 11-15 of 27 universes reach 12 by 2.5 hours (the engine session's pairs), and #517 (byte-identical world, a faster wide tick)
gives a mature field 1.34-1.40x the ticks. #517's addendum predicts universes at 10-12 inputs find about the same per SECOND, so a
higher ceiling would be level. This night is where that is seen over hours.

**Design:** one fresh field alone, the default field, engine pinned (sha1 `88818c6bcf48`, repo `38ba8644`), chained legs of 1,300 s
(`lab/port/night-leg.sh`, `NAME=ln2 FZ=/home/user/night2`), target 22 legs (about 8 hours). Read with `analyse-night.js ln2` and
`BYIN=1` (per universe, finds per tick and per second within each leg, grouped by inputs held; finds are each universe's own count
since its boot, not de-duplicated against other universes).

**What each outcome decides:**
- **CEILING HOLDS UNIVERSES BACK** if, over the last three legs, universes at 12 inputs find under half as much per second per universe
  as universes at 10-11 in the same legs (with at least 5 universes at 12): I tell the engine session that a higher `TASK_NMAX` is
  worth a fresh-field test, against #517's prediction.
- **CEILING NOT A LIMIT** if universes at 12 find at least 0.75x per second of those at 10-11 (or no class at 10-11 is left to compare,
  and universes at 12 hold their own rate from the first leg they reach 12): no ceiling test on my account.
- In between: reported, no recommendation.
- **RATE HOLDS / FALLS** as in #551 (the last three legs' new functions per tick at least half of legs 4-6's, field-wide union): holds
  means the night claim stands on the shipped engine; falls means I tell the engine session at once.
- A crash, or a boot restoring under 25 universes in two legs running, is reported; the legs before stand.

## Result (`out-long/ln2.jsonl`; `node lab/port/analyse-night.js ln2`, with `BYIN=1` for the input classes)
22 legs, 28,560 s of field time (7.9 hours), one field alone on the pinned engine `88818c6bcf48` (#517) throughout. The engine
session shipped #518, #519, #521 and #524 while it ran (#524, a 4x payment table, changes the world; the others only speed). No crash,
no failed boot, 27 universes in every sample. **Union 264,905,019.**

| Legs | New per tick (field) | Ticks per leg (k) | Inputs held | Per universe at 12: per tick, per second |
|---|---|---|---|---|
| 1-2 | 139, 278 | 77, 65 | 6-8, then 6-11 | - |
| 3-4 | 359, 370 | 47, 41 | 14 then 24 at 12 | 471, 457 / 724, 599 |
| 5-12 | 354, 354, 340, 331, 340, 344, 343, 342 | 33-38 | 26 at 12, one at 8 | 448 -> 422 / 519 -> 452 |
| 13-18 | 332, 323, 315, 313, 313, 303 | 33-36 | 26 at 12, one at 8-10 | 420 -> 382 / 440 -> 394 |
| 19-22 | 311, 302, 326, 303 | 32-34 | all 27 at 12 | 385, 389, 399, 378 / 400, 409, 404, 396 |

**RATE HOLDS.** Legs 20-22: 310 new functions a tick (30.6 million on 98,510 ticks) against 359 in legs 4-6 (41.6 million on 115,864):
0.86x, where the bar was 0.5x. It is not flat: from leg 7 the field's rate per tick eased about 1% a leg to leg 18 and then sat at
302-326. The first universe reached 12 inputs at 47 minutes, 24 of 27 by 86, and 26 by 108; the last (stuck at six to eight for six
hours) reached 12 in leg 19.
**CEILING, by the registered measure: IN BETWEEN, no recommendation.** No class at 10-11 was left after leg 4, so the rule falls to
"universes at 12 hold their own rate": per second per universe at 12 went 724 (leg 3) -> 396 (leg 22), 0.55x, under the 0.75 bar;
per tick 471 -> 378, 0.80x. Most of the per-second fall is ticks (the field's ticks per leg fell from 47k to 33k as universes widened
to 12 and stayed). **In the two legs where universes at 12 and at 10-11 ran side by side, those at 12 found MORE** per second (leg 3:
724 against 566-688; leg 4: 599 against 505), so on this evidence a universe at the ceiling is not held back relative to one below it;
what eases is the rate of a whole field that has stopped widening. Whether a higher ceiling would lift it is not answered here.
Memory: renderer peaks 4.6-7.3 GB, flat from leg 4. One universe under 1,000 alive at the end.
**Beside #551** (the engine before #516, same 7.9 hours alone): 264.9 million against 273.7 million, with universes at 12 inputs for
six hours here against nine to ten there; a count across spaces of different size is not comparable (#438), so the two unions are
not a comparison of engines.
