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
