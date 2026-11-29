# #485 — 32 payments an epoch (`TASK_PAYS` 8 -> 32), after #484: the registered set (written before pair 1)

**Why:** #484 kept working memory across epochs, changing what a creature can produce each epoch. Node screen (seen): 32 payments
1.76 / 1.57 / 2.16x, mean grade of payments lower, fewer inputs opened. Design pair (`out-pays32-design/`, seen, does not count): F
1.82x, size 17+ 1.78x (142,681 against 80,062), universes at six inputs+ 23 / 23, ticks 1.10x.

- **Arms:** the engine against `__tk('__TASK_PAYS',32)`. 8 pairs, 20 minutes, each alone, one per launch (`pays32-set.sh`); a pair cut
  short is void and rerun. Stops when SHIP is unreachable.
- **SHIP** if the median F ratio at 20 minutes is above 1.00 AND at least 7 of 8 ahead AND the median size-17+ ratio at least 0.90:
  `TASK_PAYS` defaults to 32. Universes at six inputs+ reported beside it. **Otherwise** 8 stays. Analysis: `analyse-pays32.js`.

## Result
SHIP: 8 of 8 ahead, median 1.850, size-17+ median 1.961, opening level. `TASK_PAYS` defaults to 32.
