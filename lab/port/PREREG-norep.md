# #492 — no payment twice in an epoch for one function (`TASK_NOREP` 0 -> 1): the registered set (written before the design pair)

**Why:** #491: a second pass of the task instructions let creatures re-make what they were paid for, and the new share of payments
fell from 16% to 1.6% on as many payments (0.08x by 2,000 ticks). #487: a third of all payments are a creature's own repeats, half of
them within about a thousand payments. Node screen (seen, seeds 11-13, 4,000 ticks): 1.08 / 1.18 / 1.25x, opening level (6 inputs on
all). Seed 11 at 1,000 ticks: own repeats 33% -> 19% of payments. One design pair (`out-norep-design/`, seen, does not count)
decides only whether the set runs: it runs unless the design pair's F ratio is below 0.90.

- **Arms:** the engine against `__tk('__TASK_NOREP',1)`. 8 pairs, 20 minutes, each alone, one per launch (`norep-set.sh`); a pair
  cut short is void and rerun. Stops when SHIP is unreachable.
- **SHIP** if the median F ratio at 20 minutes is above 1.00 AND at least 7 of 8 ahead AND the median size-17+ ratio at least 0.90
  AND the median ratio of universes at six inputs or more at least 0.80: `TASK_NOREP` defaults to 1. **Otherwise** 0 stays and the
  knob is removed. Analysis: `analyse-norep.js`.

## Design pair (seen, does not count)
F 1.083 (4,122,965 against 3,805,750), size 17+ 1.056, universes at six inputs+ 24 against 20, ticks 1.02x. Above 0.90: the set runs.

## Result
STOPPED after pair 7: two pairs behind (0.970, 0.928), so 7 of 8 is unreachable. Pairs 1.017, 0.970, 1.073, 1.181, 1.042, 1.094,
0.928; median 1.042, size 17+ median 1.069, six-input ratio median 1.040. **REMOVED**: `TASK_NOREP` gone, the engine is `b164aa94`'s.
