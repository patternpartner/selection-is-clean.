# #631: TNB_ALL 1 (all eight sectors in one neighbour scan) — a byte-identical speed-up, decided on ticks; registered before any timing run
**Why:** `field-cpuprof.js` on a `#long` field at its 8-input ceiling (shipped engine, 600 s warm, 120 s profiled): `taskNeighbour`
20.0% of the page's CPU, one line. Under LOOPRD a loop turns one sector per pass, so a creature asks several sectors a tick and the
#623b memo rescanned the cells for each new one. With `TNB_ALL=1`: `tnbAll` 3.1%, and per-tick work rises in share (taskOpN 0.149 ->
0.238, oSzB 0.080 -> 0.115; drawing, which is per frame, falls). Byte-identical: digests d3c82224 / 09aad8e7 / 1cd4ca31 / 19a9b957 with
the knob on. Engines frozen in scratch e631: A = engine.html with the knob at 0 (a18ed8780ba4), T = default 1 (9521e3864694).
**Runs** (`run.sh`, one per launch, alone, within-host pairs; a pair split across hosts is rerun):
 Q, the phone world: fresh `#long` fields, 1,200 s: qA1 qT1, then qT2 qA2.
 M, the mature 12-input field (copies of /home/user/sw601/prof, UNION=bits, PORT 8962), 1,500 s: mA1 mT1, then mT2 mA2.
Ticks = the sample's `K` (summed totalTicks) at the last sample minus at the first.
**SHIP `TNB_ALL` 1 only if:** (1) in EACH Q pair, ticks T/A >= 1.05; (2) Q summed S T/A >= 0.95 (the world is the same; a guard
against a slower page); (3) M summed ticks T/A >= 0.98 (where neighbour scans were under 3.5% of the CPU, one scan for all sectors
must not cost). Otherwise the knob is removed.
