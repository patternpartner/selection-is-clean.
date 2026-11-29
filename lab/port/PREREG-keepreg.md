# #484 — a creature's working memory survives the epoch (`TASK_KEEPREG` 0 -> 1): the registered set (written before pair 1)

**Why (measured):** 35-36% of all judged outputs were DIRTY (seeds 12-13, 4,000 ticks): each epoch the rows are reshuffled and every
register bit that depended on them was junked (#339's clean rule, written for sampled words). In the open world a word is a whole truth
table, so the reshuffle can be undone register by register (`oKeepRegs`), as the ground already is on read. Node (seen seeds, design):
dirty 35-36% -> 1-4%; functions 2.16x / 4.02x / 2.87x (seeds 11 / 12 / 13, 4,000 ticks; 406,289 / 409,627 / 247,710); more inputs
opened (7 / 7 / 6 against 6 / 5 / 5). Shuffle control: 0.011 and 0.027 of its twin (selected). Off is byte-identical (`1b574e9a`).

- **Arms:** the engine against `__tk('__TASK_KEEPREG',1)`. 8 pairs, 20 minutes, each alone, one per launch (`keepreg-set.sh`); a pair
  cut short is void and rerun. Stops when SHIP is unreachable.
- **SHIP** if the median F ratio at 20 minutes is above 1.00 AND at least 7 of 8 ahead AND the median size-17+ ratio at least 0.90:
  `TASK_KEEPREG` defaults to 1. Universes at six inputs or more are reported beside the count (#475's lesson). **Otherwise** removed.
- Analysis: `analyse-keepreg.js`.

## Result
SHIP: 8 of 8 ahead, median 2.166, size-17+ median 3.083; more universes at six inputs in 8 of 8. `TASK_KEEPREG` defaults to 1.
