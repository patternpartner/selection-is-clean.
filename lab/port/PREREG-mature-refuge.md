# #508 — the adaptive prey refuge (`REPL_REFUGE=2`) in a mature field (registered before any B run)

**Why (measured):** at eight hours six of #504's 27 universes are depleted (416-906 creatures against about 1,650) and have stayed so;
#507 found universes at six inputs (where the depleted ones sit) find a tenth of the opened ones' per tick. #380's adaptive refuge
stopped collapses in node (11 of 11 one-sided collapses were the default world) and found no more by 12,000 ticks; a mature field,
where collapsed universes linger, is where it could pay.

**Runs:** B1-B3 (`REPL_REFUGE=2` on #507's shipped engine), restarts of the same state. A is #507's three runs of the shipped engine
(`ob1`-`ob3`: 13.12, 13.54, 13.24 million; mean 13.30). Same rule as #507: **SHIP** if mean B >= 1.05x mean A AND all three B above
mean A (`REPL_REFUGE` defaults to 2); **REMOVED** (stays 0) if mean B < mean A; otherwise INCONCLUSIVE (stays 0). Reported beside it:
the population of the six depleted universes at the end of each run.
