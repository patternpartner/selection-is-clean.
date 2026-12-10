# #600 - TWO LIMITS IN SERIES: A WIDER ALLOWANCE, ALONE AND WITH A TABLE TWICE THE SIZE; AND REFUSALS TO THE GROUND

**The finding that predicts it.** `#563` (the `#549` run, restarts of `#562`'s end state on `#548`'s engine): a payment table of 2^20
cut the outputs refused by a full table (`full/outs` 0.25 -> 0.18), but payments a creature-tick stayed flat (4.17 -> 4.21) and new
words dropped unpaid over the 255 allowance rose (`gNew/outs` 0.11 -> 0.16). The sum of the two losses barely moved (0.36 -> 0.34).
Read as two limits in series: an output the table stops refusing reaches the allowance, which the busiest creatures fill (mean paid
~208 a creature an epoch at 255, outputs ~405). So relieving ONE limit moves the loss to the other.

**Prediction, stated before any run.** B (allowance 1,023 alone) moves outputs from `gNew` to `full` and pays about the same: count
level. C (allowance 1,023 AND the table at 2^20) relieves both: payments a creature-tick rise and the count rises. If B wins alone,
the series reading is wrong (the table had room for them); if neither wins, payments are bounded by something else (the rebuild's
keep-recent rule, or the grading cost of new slots) and the payment line is closed at 255.

**Arm D, named as the next arm by `PREREG-nfl20.md` and by `#563`.** An output refused by a full table is dropped entirely
(`if(T<0)return;`), while a new word over the allowance goes to the ground unpaid (`TASK_GNEW`, `#457b`: 1.81x in fields). D sends
refusals that are new to the universe to the ground the same way (`TASK_GFULL` 1). It pays nothing more and counts nothing
directly, so any gain is through what neighbours build on (as `#457b`'s was). Prediction: weaker than `#457b`, because a refusal
is a function the table had no room for, not one past a creature's own allowance; stated as a direction only (D >= A).
`TASK_GFULL` defaults off and is byte-identical (`3df45970`); it is live where a table fills (`TASK_NFL=17`, SEED 3, 2,000 ticks:
`c8731b17` off, `a62bbe20` on).

**The code.** `tPN` is now a Uint16Array and `TASK_PAYS` clamps at 65,535 (was a Uint8Array clamped at 255). At the shipped 255 the
counter never passes 255, so the world is byte-identical: digests `3df45970` (TASKS, SEED 3, 2,000 ticks), `b4b4f502` (no TASKS),
and the 12-input world (SEED 11, 1,500 ticks: `ca7a0d24`). `tPN` is not saved, so a reload is unchanged. The knob is live
(`TASK_PAYS=4` gives `da073b07`) but `TASK_PAYS=1023` is identical to 255 in that node world: no node creature reaches 255 by
2,000 ticks, which is why this needs the night's end state. The run's own check that B is live: paid a creature an epoch above 255
for some creatures, or `gNew/outs` falling against A.

**Design (run by the measuring session, which holds the state).** Mature restarts of `#562`'s field as saved at the end of its last
leg (profile and union as `#562` left them; `UNION=bits`), alone, its own port, 1,300 s a run, one host for the whole set, base arm
inside. A = the engine at this commit (`TASK_PAYS` 255, `TASK_NFL` 19); B = A with the one literal `__tk('__TASK_PAYS',255)` ->
`1023`; C = B with the one literal `__tk('__TASK_NFL',19)` -> `20`; D = A with the one literal `__tk('__TASK_GFULL',0)` -> `1`. Order
A1 B1 C1 D1 D2 C2 B2 A2 A3 B3 D3 C3 (twelve runs, about 4.5 hours). A restart onto another host,
or A-arm ticks moving by more than 15% between A runs, voids the runs after it.

**Rule, applied to B, C and D each against A.** An arm PASSES if ALL of:
1. **more**: mean distinct functions added (field-rate `F`, last sample minus first) >= 1.05 x A's;
2. **not shallower by count**: new functions at uncapped grade >= 255 (`ev.z255` summed over universes at the last sample), mean
   over runs, >= 0.95 x A's;
3. **not shallower in total depth**: summed uncapped grade of new functions (`ev.zSum`), mean over runs, >= 1.00 x A's;
4. **no harm to populations**: universes under 1,000 alive at the last sample, summed over the arm's runs, <= A's sum + 3;
5. **(C only) the page holds**: every universe reports at the last sample in every C run (a 2^20 table adds about 1 GB to the
   renderer; `#563`'s B peaked 9.3-10.1 GB and held).

**Decision.** D is decided on its own: it ships (`TASK_GFULL=0` restores) if it passes, whatever B and C do, because it
touches only outputs that are otherwise dropped. For the allowance: neither B nor C passes: not shipped, the allowance stays 255 and the payment line is closed (no further allowance or table
test without a new measured predictor). Only one passes: it SHIPS (`TASK_PAYS=255` and, for C, `TASK_NFL=19` restore). Both pass:
B ships unless C's count is >= 1.05 x B's, in which case C ships (C costs a gigabyte; it must buy something for it). Reported, not
gated: `ev.gFull` (D: how many refusals reached the ground), `full/outs`, `gNew/outs`, paid a creature-tick and a creature an epoch (`lab/port/legs.py`), ticks, mean uncapped grade.
If shipped: a fresh-field pair reading `OPEN.n` at 20 minutes (engine session) and a night (measuring session).
