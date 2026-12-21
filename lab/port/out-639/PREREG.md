# #639 — TASK_PUB 2 (a creature shows its neighbours only functions new to the universe): decision set, registered before any decision run
Design (one fresh pair, `PLAN.md`): at 18 minutes 1.90x the new functions (S), field union 1.84x, mean formula size of what was new 1.70x,
ticks 0.96x; dirty outputs 21% -> 2%. The gain may be mostly the dirt that follows an opening, which a mature world at its ceiling does not
have, and #628 lost at the ceiling after winning in the transient. So the ceiling decides. Engine (knob default 0) as committed with this
file; B is `#arms=TASK_PUB:2`, or for the phone a copy with the default 2. Every run alone, `UNION=bits`, one host; `lscpu`/`uname` logged
per run; a pair split by a container restart is re-run whole.
1. **Mature 12-input (primary).** Copies of `/home/user/sw601/prof` (PORT 8962), 1,200 s, order A1 B1 B2 A2 A3 B3 (pairs 1-3).
   Measure: S gained from the 600 s sample to the last, and z255 summed over universes (slot ev) over the same window.
2. **Phone gate.** Copies of `/home/user/ph-prof` (PORT 8962), `HASH='#long'`, 2 cores, DEVMEM=4, 1,200 s, A then B. Gate: S over the last
   10 minutes B/A >= 0.95, and memory (sample `M`) peak B <= 1.10x A.
3. **Fresh (unseen).** Two pairs of fresh default fields (bare link against `#arms=TASK_PUB:2`), 1,080 s (the design arm was killed for
   memory at ~19 min with the rig's union in memory). Each pair B/A on S at the last sample >= 1.20.
**SHIP** (default `TASK_PUB` 2) if, in set 1, the geometric mean of the three pairs' S ratios >= 1.10, at least 2 of 3 pairs > 1.00, and
the geometric mean of the z255 ratios >= 0.90; AND set 2's gate passes; AND set 3 passes. **NOT SHIP** if set 1's S geo mean < 1.00, or the
phone gate fails. Otherwise INCONCLUSIVE: the default stays 0.

## Result: NOT SHIP (the phone gate failed). The default stays 0; `TASK_PUB` stays as an opt-in knob.
- **Set 1 (mature 12-input), PASS:** S 1.212 / 1.143 / 1.049 (geometric mean 1.133, 3 of 3 above 1), z255 1.318 / 1.128 / 1.051
  (geo 1.160), ticks 0.997 / 0.958 / 0.970. Six runs, one host (v3140), no restart.
- **Set 2 (phone gate), FAIL:** S over the last 10 minutes 0.925 (bar 0.95); memory peak 0.607 (passes). Per tick B found 1.43x by the end
  (21.4 against 15.0 thousand a tick) on 0.63x the ticks (4,173 against 6,662 in the window). B paid 80% of its outputs (A 51%; dirty
  0.9% against 16%, refused 12% against 26%), 1.6x the payments per VM step, and at 8 inputs a payment's fixed work (grade, table, lifetime
  record, ground) is dear against a 256-bit word: B ran 0.70x the steps a minute. At the end both found about 8.5-8.8 million a minute.
- **Set 3 not run:** with the gate failed it could not change the verdict.
