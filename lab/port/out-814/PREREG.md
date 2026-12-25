# #814 (measuring session): DO CREATURES STAY WHERE THEY ARE BORN? — registered 25 Dec before any run (time = the commit adding this file)
Asked by the engine session (13:27 UTC) before it designs #714 (regions that ask for different things). Node, shipped `engine.html` (git hash-object fdeb661de709, sha1 52f8a40f1c3b), three grown phone saves (#808's horizon leg-20 saves,
`/home/user/h704-snap/A-L20-{collective,u0,u1}.json`; 1,610-1,641 alive, 8 inputs), 2,000 ticks each, SEED 1, `TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20`, cosmos as shipped. `stay.js` reads positions, births (wrapping addParticle) and
payments (`__taskOnPay`), follows slots through `compact()` with novelty-shadows' COMPACT hook, and draws nothing. Only creatures BORN during the run count for (1)-(4); the world's edges are soft walls, so distance is plain.
1. Distance from birth place at ages 50, 100, 200, 400 ticks, as a share of the world's width: median and 90th percentile.
2. Distance from a newborn to its parent at birth (share of width).
3. Regions fixed at the start from the living: 2 halves (cut at the median x) and 4 quarters (median x, then each half at its own median y), equal numbers. Share of the run's newborns that die in the region they were born in (of those
   that die in the run); share of all living that are in a different region than 100 ticks before, per 100 ticks; and, for newborns that live 400+ ticks, the share that ever leave their birth region.
4. Share of a newborn's payments made while in its birth region.
**Reading (the engine session's)**: under about 10% changing region in a life, regions are worth a model; over 50%, drop the idea or make region a thing a creature inherits. I report the numbers and both region cuts; it decides.
**Fix after the first run (25 Dec, ~13:55 UTC), before reading it**: the per-100-tick change share counted a newborn in a reused slot against the dead occupant's region (r2p was not reset at birth), so births read as moves (0.10-0.22 a 100
ticks, while the collective's newborns sat 0.003 of the width from their birth place at every age). Reset at birth and rerun; only that measure changes (the first run's files are kept as `stay-*.run1.json`).
