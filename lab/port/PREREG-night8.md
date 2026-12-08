# #557 — innovation at the ceiling over a night: do functions keep becoming ESTABLISHED once every universe holds 12 inputs? (registered before leg 1)

**Why:** #510-#511 found that new functions which become ESTABLISHED (paid 50+ times in a later 1,000-tick window) arrived almost only
right after an input opened, so a world that stops widening stops innovating however much novelty it still counts. Since #516 every
universe reaches the 12-input ceiling within about 90 minutes, and #552-#556 show novelty per tick holding or rising for the rest of the
night. Whether INNOVATION holds there too has never been measured in a field. #537 (engine session, world-identical) counts it in the
engine: `seen().ev.est` (cumulative since boot), split by age at establishment (estA1, estA2, estA4).

**Design:** one fresh field alone, default field, pinned engine sha1 `d6efd004605f` (main `e56a0fc4`; #528 + #530 + #537, the shipped
world), same chaining as #553-#556 (22 legs of 1,300 s, `night-leg.sh`, `NAME=ln9 FZ=/home/user/night7`, `UNION=bits`), host kernel
6.18.44-fc-v1362. A reload starts `est` clean, so it is read per leg: established functions per 1,000 ticks, summed over universes,
differenced within each leg (a universe that re-boots mid-leg is skipped), with the first 1,000 ticks of each leg excluded (a function
must be born and then paid 50+ times in a LATER window, which a reload cuts). Also read: the uncapped grade of what is new
(`ev.zSum/zN`), the share above 255, union new per tick, depleted universes.

**Readings (registered before leg 1):**
- **INNOVATION STOPS AT THE CEILING** if established functions per 1,000 ticks in legs 20-22 are under 0.25x their rate in legs 2-3
  (when universes are still opening inputs) AND under 0.5x legs 6-8 (the first legs with every universe at 12): I tell the engine
  session at once, as the measured long-horizon gap on today's engine (novelty without innovation, #510's wall).
- **INNOVATION HOLDS** if legs 20-22 are at least 0.5x legs 6-8.
- In between: reported, no claim.
- Novelty (union new per tick, legs 20-22 against 4-6) is reported beside it as in #551-#556, with the 0.5x bar.
