# #507 — a lower opening bar (`TASK_OPENP` 50 -> 30) in a mature field (registered before any B run)

**Why (measured):** in #504's field at eight hours (run `za4`), universes at six inputs found 50 new functions a tick each, at eight
255, at nine 382, at ten 463 (on similar ticks). Nine of 27 have held six inputs for the whole night. Their opening share (`za5`, the
fraction of a window's payments for functions depending on every input held) is 0.23-0.45, under the 0.5 bar; seven of nine are at
0.28 or more. Six of the nine are depleted (416-906 creatures), so opening and health go together; this tests the causal half.

**Runs:** B1-B3 (`TASK_OPENP=30`), restarts of the same state (`mature-run.sh`, 1,300 s). A is the five shipped runs `za1`-`za5`
(12.29, 12.51, 12.16, 13.34, 11.97 million; mean 12.45).
- **SHIP** if the mean of B is at least 1.05x the mean of A AND all three B runs are above the mean of A AND fewer universes hold six
  inputs at the end than at the start in every B run: `TASK_OPENP` defaults to 30.
- **REMOVED** if the mean of B is below the mean of A.
- **Otherwise** INCONCLUSIVE; if B opened the stuck universes and the count is level, a long pair of fresh fields is the next design
  (opening's benefit may need longer than 22 minutes to arrive); if B opened nothing, the bar is not what holds them.
