# #549 - A PAYMENT TABLE TWICE THE SIZE, RESTARTED FROM A NIGHT WHERE THE TABLE BINDS (`TASK_NFL` 20, was 19)

**The finding that predicts it.** The measuring session's #562 night on #548's engine (`4cf0028cd4b2`, `ln13.jsonl`, read per leg with
`lab/port/legs.py`): outputs per creature-tick rose 1.96 -> 8.10, but PAID outputs per creature-tick plateaued at 4.0-4.2 from leg 10,
while outputs refused by a FULL payment table (`ev.full/outs`) rose 0.009 -> 0.236-0.248 (legs 17-22). The allowance (255) never binds
(`gNew/outs` <= 0.11). The table (2^19 slots, `#524`) is rebuilt at an epoch boundary once it is 85% full, keeping the most recently paid
half; new functions then take slots until 90% and every later new function that epoch is refused. A refused output is DROPPED: not paid,
not recorded, not written to the ground (`if(T<0)return;`). #524 set 19 when refusals were 8% at 32 payments an epoch; payments since rose
about eightfold. The same shape as #545/#546/#548: a limit set against earlier creatures.
Estimate: at #562's late rate (~1.9 refused outputs per creature-tick, ~1,670 creatures) a universe needs ~160k more new slots an epoch;
doubling the table raises the per-epoch room from ~210k to ~420k.

**Cost.** About 55 bytes a slot: +29 MB a universe, about +0.8 GB a field. A rebuild sorts and copies up to half the table, now twice as
many entries. The pools are not saved (a reload starts them empty), so a restart from a saved state is clean under either size.

**Design (run by the measuring session, which holds the state).** Mature restarts of #562's field as saved at the end of its last leg
(profile and union as #562 left them; `UNION=bits`), alone, its own port, 1,300 s per run, one host for the whole set, base arm inside.
A = `4cf0028cd4b2` (`TASK_NFL` 19); B = the same engine with the one literal `__tk('__TASK_NFL',19)` -> `20` (assert one match). Decision runs
in order A1 B1 B2 A2 A3 B3. A restart onto another host, or A-arm ticks moving by more than 15% between A runs, voids the runs after it.

**Rule.** SHIP (`TASK_NFL` 20 under TASKS; `TASK_NFL=19` restores) if ALL of:
1. **more**: mean(B) >= 1.05 x mean(A) distinct functions added (field-rate `F`, last sample minus first);
2. **not shallower by count**: B's new functions at uncapped grade >= 255 (`ev.z255`, summed over universes at the last sample), mean over
   runs, >= 0.95 x A's;
3. **not shallower in total depth**: B's summed uncapped grade of new functions (`ev.zSum`), mean over runs, >= 1.00 x A's;
4. **no harm to populations**: B's universes under 1,000 alive at the last sample summed over its runs <= A's sum + 3;
5. **the page holds**: every B run samples all 27 universes to the end (no renderer crash, no universe lost to memory).

If (1) fails: not shipped, 19 stays, and the full-table refusal is written up as not the limit it looks like. If (1) holds and any guard
fails: not shipped, written up. Reported, not gated: `full/outs`, paid per creature-tick, ticks, mean uncapped grade, renderer peak memory
if the rig logs it. If shipped: one fresh-field pair (`OPEN.n` and memory at 20 minutes; the engine session), and a night (the measuring
session). Not tested here: sending full-table refusals to the ground as over-allowance words go (`TASK_GNEW`'s path); that is the next
arm if the table is not the limit.
