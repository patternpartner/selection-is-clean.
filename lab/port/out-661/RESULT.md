# #661: does anything read cluster-VM registers 4/5 (the reflex signal)? Today's engine, 3,000 ticks, 3 seeds, two worlds.
Arms: intact; sever (reflex write off); shuf (each cluster gets another cluster's reflex values); ifill/sfill (all registers zeroed after
every cluster call, a leakage check); iplant/splant (POSITIVE CONTROL: every cluster call first deposits register 4 into the field by
op 9 at k=1, full strength, with the reflex intact or severed). Counters count EXECUTED cluster instructions.

| world | seed | executed cluster instructions | executed reads of r4/r5 | intact = sever = shuffle? | planted: intact != severed? |
|---|---|---|---|---|---|
| old (no TASKS) | 1 | 2.50M | 0 | identical | differs |
| old | 2 | 2.73M | 0 | identical | differs |
| old | 3 | 2.54M | **92,192** | identical | differs |
| computing (TASKS) | 1 | 16.4M | 0 | identical | differs |
| computing | 2 | 16.3M | **6,645** | identical | differs |
| computing | 3 | 15.1M | **398,296** | identical | differs |
Op 16 executed 0 times; op 22 with its second operand on r4/r5: 0 in the natural arms. Zeroing all registers after each cluster call
(seed 1, both worlds) changed nothing: no leakage of cluster-VM leftovers into anything else. Mean vmGain 0.98-1.01 throughout.

Reading: the control works (a reader that writes the signal to the field makes the arms diverge on 6 of 6), so the null is a real null.
On 3 of 6 seed-worlds the signal IS read (up to 398 thousand executed reads in 3,000 ticks) and the world is still bit-identical with the
signal severed or replaced by another cluster's: read, not used. A correction to my first reading of the code: cluster programs copy the
germline's instructions, which the germline pick replaces with an evolved creature's program, so readers do arrive; "no variation operator
can make one" was false. What the reads feed is not yet traced (a register later overwritten, or an action scaled by 0.0015 that rounds out).

## #661b (correction): addressed, not read
Op-4 planted reader (through the 0.0015 scaling): intact != severed on 6 of 6, so rounding does not hide the signal.
Value traces (digests equal to the untraced runs): of the executed instructions naming r4/r5, all but 699 are bound opcodes (238 / 421 / 426)
whose slot holds no atom (no-ops); the 699 are op 2 on one seed-world, whose product is unused at program end. Programs carrying them: 22, 233,
38 (as many lineages). So: DELIVERED, ADDRESSED, not READ. The table's "executed reads" column above counts addressing.
