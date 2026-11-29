# #489 — INPUT drawn less often in TASK mutation (`TASK_INW` 20 -> 10): the registered set (written before the design pair finished)

**Why:** #488: constructions on built words are 3-6x likelier to be new than ones that mix in a fresh input, and the input-mixing
kind is about 60% of outputs. The draw picks one of five task ops uniformly (INPUT 20%). Node screen (seen, seeds 11-13, 4,000 ticks):
10% 1.11 / 1.11 / 1.10x, 5% 1.20 / 0.72 / 1.85x, 35% 0.99 / 0.95 / 1.04x, opening level in all (6 inputs). 10% is the one dose
with a direction on every seed. One design pair (`out-inw-design/`, seen, does not count) decides only whether the set runs:
it runs unless the design pair's F ratio is below 0.90.

- **Arms:** the engine against `__tk('__TASK_INW',10)`. 8 pairs, 20 minutes, each alone, one per launch (`inw-set.sh`); a pair cut
  short is void and rerun. Stops when SHIP is unreachable.
- **SHIP** if the median F ratio at 20 minutes is above 1.00 AND at least 7 of 8 ahead AND the median size-17+ ratio at least 0.90
  AND the median ratio of universes at six inputs or more at least 0.80 (inputs are what opening needs; #475 shipped a delay no
  guard read): `TASK_INW` defaults to 10. **Otherwise** 20 stays and the knob is removed. Analysis: `analyse-inw.js`.

## Design pair (seen, does not count)
F 1.021 (4,043,209 against 3,954,548), size 17+ 1.204, universes at six inputs+ 22 against 26, ticks 1.07x. Above 0.90: the set runs.

## Result
STOPPED after pair 5: two pairs behind (0.967, 0.898), so 7 of 8 is unreachable. Pairs 1.123, 1.191, 1.080, 0.967, 0.898; median
1.080, size 17+ median 1.063, six-input ratio median 1.043. **REMOVED**: `TASK_INW` gone, the engine is `b164aa94`'s exactly.
