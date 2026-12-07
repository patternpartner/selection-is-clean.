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
