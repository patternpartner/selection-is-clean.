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

## Amendment before leg 3 (feasibility, not results)
The registered reading skips each universe's first 1,000 ticks of a leg. A universe runs only about 1,100-1,700 ticks a leg here
(45,000 field ticks / 27 in leg 2, falling later), so leg 1 counted 19 universes, leg 2 only 7, and later legs would count almost
none: the rule cannot be computed. **Amended (before any ruled leg, 2-3 or 6-8, is complete): establishment per 1,000 ticks over the
WHOLE leg, every universe that did not re-boot in it.** A reload cuts establishment at every leg start, which biases every leg down by a
share that grows as ticks per leg shrink, i.e. AGAINST the late legs: this amendment makes "stops" easier to reach, not "holds". The
thresholds (0.25x legs 2-3, 0.5x legs 6-8) are unchanged. `analyse-est.js` reports both (`WHOLE=1` for the amended reading).

## Result (`out-long/ln9.jsonl`; `WHOLE=1 node lab/port/analyse-est.js ln9`, `analyse-night.js ln9`)
22 legs, 7.9 hours of field time, one field alone, pinned `d6efd004605f` (the engine before #538, which shipped during the run), host
v1362, no crash, no failed boot, 27 universes in every sample (lowest 1,085). **Union 611,093,502**, the largest night measured.

Established functions per 1,000 ticks (whole leg, amended reading), legs 1-22: 26.4, 5.4, 5.8, 3.3, 0.46, 9.9, 3.8, 4.1, 3.7, 1.6, 0.9,
6.5, 0.24, 1.1, 6.8, 6.9, 1.1, 2.6, 0.73, **0.00, 3.30, 4.34**. Every universe at 12 inputs from leg 7.
**Legs 20-22: 2.55, against 6.00 in legs 6-8 (0.43x) and 5.57 in legs 2-3 (0.46x). By the registered rule: IN BETWEEN, no claim**
(HOLDS needed 0.5x of legs 6-8; STOPS needed under 0.25x of legs 2-3 as well). It is close to the HOLDS line, and the amended reading
is biased against the late legs (shorter legs, a bigger share cut by each reload).
**Novelty: union new per tick legs 20-22 at 897 against 748 in legs 4-6, 1.20x**; the uncapped grade of what was new rose 41 -> 1,476 by
leg 6 and held at 1,560-1,630 from leg 7 to the end, 96-97% of it above the old 255 cap.
**How to read the establishment number (the engine session's #543, read-only probe):** established functions are almost all SIMPLE
(1-3 inputs, mostly exactly 2, grade 8 or less); deep functions, ~99% of what is new, almost never establish. Over 12 inputs there are
only 660 functions of exactly two inputs and about 48,000 of exactly three, so establishment counts a world using up a finite stock of
simple functions, which each opening refills. On that reading its bursts at the ceiling (legs 6, 12, 15-16) are that stock, not
building, and the building question at the ceiling is the rate and depth of what is new: 1.20x and flat-high here. #542: the night's new
functions hold at about 0.4 of a random 12-input table's grade (3,805), flat from leg 6 to 18.
