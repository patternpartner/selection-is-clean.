# #555 — a night on #528's engine: does any universe stay depleted across a reload? (registered before leg 1)

**Why:** #553-#554 found collapses that never fully regrew (#553: three universes under 1,000 for up to 14 legs; #554: two, partly
regrown to about 1,100). The engine session traced them to the cosmos's law trials: a reload kept a proposed law (most often a dearer
birth) but not its trial, so it was never judged. #528 (shipped, `LAW_TRIALSAVE` 1) saves the trial and, on load, returns any law that
was never KEPT to its default; in its mature restarts depleted universes went 2,2,2 -> 0,0,0. This night checks that under the same
chaining as #553/#554 (a reload every 22 minutes), from a fresh field, over a night.

**Design:** one fresh field alone, default field, pinned engine sha1 `e1aebad0a1fe` (main `3920e705`, #528; no REPL_RANK), 22 legs of
1,300 s (`night-leg.sh`, `NAME=ln7 FZ=/home/user/night5`), same host as #554. Field-rate column 14 carries each universe's cosmos state
(birth cost, trial, verdicts, moved laws); column 13 the life counters; column 12 the output mix.

**Readings (descriptive, the engine session's claim; registered before leg 1):**
- **SUPPORTED** if every universe that ends a leg under 1,000 alive is at or above 1,000 at the end of the following leg (one reload
  later), and no universe is under 1,000 at the end of three consecutive legs.
- **CONTRADICTED** if any universe is under 1,000 at the end of three consecutive legs (two reloads); reported with its column 14
  (birth cost and moved laws) so the engine session can see whether a law was held.
- Reported per leg beside it: universes under 1,000, the count of universes with any moved law and with birth cost away from 0.25,
  and the field's new functions per tick (legs 20-22 against 4-6, as in #551-#554, no rule) and output mix (paid, copy, trivial), so
  #554's slowing-while-full can be compared on an engine where no law stays frozen.

## Result (`out-long/ln7.jsonl`; `analyse-law.js ln7`, `analyse-night.js ln7`)
22 legs, 28,560 s of field time (7.9 hours), one field alone, pinned `e1aebad0a1fe` (#528). Two container restarts: one killed leg
16 partway (its four samples dropped, the leg rerun from the saved field and the chain; 27 of 27 restored), and one between legs 19
and 20 moved the session to another host (kernel v1300 -> v1362). Per-tick figures are unaffected; ticks per leg and per-second
figures are not comparable across the restarts. **Union 538,329,339** (#554: 323.1 million; #553: 444.9 million; one field each).

**SUPPORTED.** No universe ended any leg under 1,000 alive (longest run 0), and no sample of any universe in the whole night fell under
1,000 (lowest 1,093). No universe's birth cost left 0.25 at any leg end. The cosmos was busy throughout (23-27 trials running per leg,
every universe with some law moved, 36 different laws moved somewhere by the end), so this is not a quiet cosmos: it is one whose
unjudged moves no longer outlive a reload.
**Field rate (no rule): legs 20-22 at 445.0 new a tick against 423.6 in legs 4-6, 1.051x** (#554, same chaining, engine before #528:
0.436x). Per universe the rate ROSE through the night: own finds per tick 501 (leg 4) -> 573 (leg 22), median 510 -> 583. The output
mix drifted as in #553-#554 and then held: copies 0.13-0.14 (legs 3-4) -> 0.24-0.26 from leg 13 to the end, paid 0.52 -> 0.43-0.47.
So the copy drift is not what slowed #554 by itself: here it plateaued at the same level and the rate rose.
**What this changes in the reading of #554:** #554's slowing-while-full and its two collapses happened on the engine that kept unjudged
laws across reloads; on #528's engine, same chaining, same host as #554 for legs 1-19, neither appeared. One field each, so this is
consistent with frozen laws (of which birth price is one of 36) being #554's decline, not shown to be.
