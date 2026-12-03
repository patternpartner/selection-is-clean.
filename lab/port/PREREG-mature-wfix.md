# #511 — a constant opening window (`TASK_OPENWFIX=1`) in a mature field (registered before any B run)

**Why (measured, #510-#511):** established functions arrive only after an input opens, and the doubling window makes openings
exponentially rarer (at eight to eleven inputs, a universe evaluates every 8,000-64,000 ticks). In node a world that kept opening kept
establishing (seed 12), at 1.49x the time per tick.
**Runs:** B1-B3 (`TASK_OPENWFIX=1` on #507's shipped engine), restarts of #504's field (`mature-run.sh`, 1,300 s). A is #507's three
runs of the shipped engine (13.12 / 13.54 / 13.24 million, mean 13.30). **SHIP** if mean B >= 1.05x mean A AND all three B above mean
A; **REMOVED** if mean B < mean A; otherwise INCONCLUSIVE (removed). Reported: inputs held at the end, ticks.

## Result
B1 13,548,343 on 56,776 ticks, B2 13,646,003 on 55,454, B3 13,330,121 on 55,933 (mean 13,508,156) against A 13.12 / 13.54 / 13.24
million on 64-66 thousand ticks (mean 13,297,673): **1.016x, INCONCLUSIVE: removed.** Per tick about 1.19x (as much on 15% fewer
ticks); universes at 12 inputs, the ceiling, rose from 1 to 5 in every run.
