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
Both pairs ran all seven legs (9,060 s of field time each, about 151 minutes); every reload in both fields of both pairs restored
27 of 27 universes, so both count. op2 paused for about five hours between legs 3 and 4 (the session hit a usage limit); both of
its fields were saved and reloaded as at every other leg boundary, so the pair is continuous in field time.

| | F (OPENP 30) | F (OPENP 50) | **R** | R7 (last leg) | ticks 30/50 | size 17+ last leg | inputs held at end, 30 | at end, 50 |
|---|---|---|---|---|---|---|---|---|
| op1 | 50,622,805 | 33,300,317 | **1.520** | 1.313 | 0.954 | 1.40 | 27 at 8 | 22 at 6, 4 at 7, 1 at 8 |
| op2 | 47,665,035 | 29,978,453 | **1.590** | 1.705 | 0.951 | 1.84 | 26 at 8, 1 at 9 | 25 at 6, 2 at 7 |

Cumulative R by leg: op1 1.11, 1.28, 1.46, 1.54, 1.56, 1.56, 1.52; op2 1.05, 1.26, 1.41, 1.51, 1.56, 1.58, 1.59.
Per-leg R: op1 1.11, 1.43, 1.88, 1.82, 1.65, 1.51, 1.31; op2 1.05, 1.47, 1.70, 1.93, 1.84, 1.67, 1.71.
**CONFIRMED (R >= 1.0 in both pairs): `TASK_OPENP` 30 stays, and #507's caveat ("not measured from a field's start") is answered.**
The two pairs agree on the level (1.52, 1.59) and not on the trend in the last legs (op1's lead per leg narrowing to 1.31 as its
OPENP-50 field began opening, op2's holding at 1.7). Under OPENP 50 most universes were still at six inputs at 151 minutes in both
pairs; the lower bar had all universes at eight by about two hours. The mean formula size of what was new in the last sample: 55.0 /
53.4 under 30 against 34.9 / 28.7 under 50 (grades are not comparable across input counts: an upper bound that loosens with each input).
Depleted universes (under 1,000 alive) at the end: 1 and 1 under 30, 1 and 3 under 50. Renderer memory for a pair peaked at 11.0-11.2 GB.
