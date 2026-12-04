# #550 — the lower opening bar FROM A FIELD'S START, over hours (`TASK_OPENP` 30 against 50), registered before any leg runs

**Why:** #507 shipped `TASK_OPENP` 30 (was 50) on restarts of #504's eight-hour field: 1.068x in 22 minutes, six-input universes
9 -> 1-4. That is a causal test in a MATURE field. It does not show that the lower bar from a field's start is better: opening earlier
costs ticks earlier (every task op runs over a word that doubles with each input, #496, #511), and #475/#476 found that 20 minutes
cannot see when a fresh field opens. Only long pairs of fresh fields can.

**Design:** `long-pair.sh` (one leg per harness launch, both fields of a pair running together on this machine, each reloading its own
profile and chaining its own union). Base = the shipped engine (`TASK_OPENP` 30; engine sha1 `3781fed31ebf`, repo `2312dbea`); arm
`op50` = a copy with `__tk('__TASK_OPENP',30)` -> `__tk('__TASK_OPENP',50)`, nothing else. Default field (no hash: the collective
mind learning, as a viewer gets it). Legs of 1,300 s. **Seven legs per pair (about 152 minutes of field time)**. Two pairs, `op1`
then `op2`, run one after the other, never beside other jobs. Memory logged per leg (`memwatch.sh`). If the engine session ships a
default while a pair is running, that pair finishes on the engine it began on (the copy is made per leg from `engine.html`, so the
base engine is pinned by checking out `3781fed31ebf`'s `engine.html` into a frozen file before each leg if `engine.html` has moved;
recorded in the result).

**Measure:** the union F (distinct functions ever paid anywhere in the field) at the end of leg 7, ratio R = base (30) / op50 (50).
Read beside it, not ruled on: the last leg's new functions ratio (R7), size-17+ of what is new, ticks, and inputs held (`OPEN.n`).
**A count across spaces of different size is not comparable (#438)**: the lower bar opens more, so a count gain is partly mechanical.
For that reason a ratio at or above 1 is weaker evidence FOR the bar than a ratio well under 1 is AGAINST it, and the rule is
asymmetric on purpose.

**What each outcome decides:**
- **REVERT to 50** if R < 0.90 in BOTH pairs AND R7 < 1.0 in both (the lower bar costs a fresh field more than a sixth by 2.5 hours
  and is not catching up in the last leg). `TASK_OPENP` default goes back to 50 and the engine session is told at once.
- **CONFIRMED** if R >= 1.0 in both pairs: the lower bar is not worse from a field's start; 30 stays, and #507's caveat is removed.
- **Otherwise INCONCLUSIVE, 30 stays** (it is shipped and has a positive mature-field test). That includes the pairs DISAGREEING
  (one under 0.90, the other at or above 1.0): one long pair cannot carry a long-horizon claim, so a disagreement is reported as
  disagreement and a third pair runs only if one pair is under 0.90 (the only case where a third pair could move the default).
- Whatever the verdict, a pair in which either field lost universes on a reload (a boot restoring under 25 of the field's universes,
  read from the samples' `pop`/`bootT`) or crashed for more than one leg is reported and does not count; it is replaced by a new pair.

## Result
(written after the runs)
