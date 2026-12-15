# #622 design: a solo run may take 4x its program's length in steps (TASK_STEPX 4; 2 before), on a MATURE field

Measured predictor (`probe-loops.js`, out-622/): in a 12-input node world, seed 13 evolved a loop over its task core near tick 2,500:
outputs executed per creature-tick 1.9 -> 6.3-6.7 on two OUTPUT ops, new functions per window 1.05M -> 2.08M. Seed 12 instead added OUTPUT
ops (2 -> 3.3) with ~3 executed and no rise in new. Across #621's mature field, outputs per creature-tick ran 2.8-12.4 by universe and
correlated +0.63 with new per creature-tick. The loop's passes are bounded by the step cap (2x program length).

Design pair: copies of /home/user/sw601/prof (port 8962), alone, 1,200 s. A = #621's a1 (engine 3ef6e8995766, byte-identical to this
engine at TASK_STEPX 2; same host, run ~2 hours earlier). B = this engine with TASK_STEPX 4 (one token). Measure: sum over universes of
(n - boot) at the final sample, and per tick.
- B/A >= 1.10 on the count -> a registered mature set (three against three, interleaved, base runs inside the set).
- Otherwise not pursued; recorded.
A dearer tick is expected (more task ops a tick): the count per real time is the measure, not per tick.
