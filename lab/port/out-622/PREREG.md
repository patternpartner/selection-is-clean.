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

## B result (registered rule: not pursued alone)
B (STEPX 4) 128.2M against A 119.2M: 1.075x on the count, 1.148x per tick on 0.94x the ticks. Outputs 455M -> 569M, and the payment
table's refusals of would-be-new functions doubled (2.5% -> 4.8% of outputs; 0.097 -> 0.218 of the new count). Two limits in series (#600).

## C, registered before it runs: the step cap AND the table's admission together
Knobs added (default off, byte-identical: 51765b15, 8875062e, 19a9b957): TASK_RBFULL=1 rebuilds the payment table the moment it is full
instead of refusing new functions until the next epoch boundary; TASK_KEEPSH (keep a quarter) is not in this arm. A node check on seed 13
could not reach the binding state (the draw order moved and no arm evolved the loop by 4,000 ticks), so the design is in the field.
C = engine with TASK_STEPX 4 and TASK_RBFULL 1, same mature restart, alone, 1,200 s; against A1 (same host).
- C/A >= 1.15 on the count -> a registered mature set (A and C, three each, interleaved, base inside the set).
- Otherwise: the cap and the rule are recorded as not pursued.
