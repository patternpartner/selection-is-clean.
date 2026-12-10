# #548 - 255 PAYMENTS AN EPOCH, RESTARTED FROM A NIGHT WHERE 128 BINDS (`TASK_PAYS` 255, was 128)

**The finding that predicts it.** The measuring session's #560 night on #546's engine (pinned `67df2d178ddb`): mean payments a creature
an epoch sat flat at 99-105 from leg 5, but new words dropped unpaid over the allowance (`gNew/outs`, `lab/port/legs.py`) climbed 0.009 ->
0.255, past 0.15 at leg 9. A mean under the cap with a quarter of outputs dropped means the cap binds for the busiest creatures. #559 at
64 showed the same climb (0.02 -> 0.30) and #546 then won 1.21x.

**Why not the old mature design.** In #546's mature set (copies of `wf2-wfix`) B at 128 ran 63-67 a creature an epoch and `gNew/outs`
0.016-0.029: those creatures never reach 128 inside 1,300 s, so a restart of `wf2-wfix` cannot see this change. The state where it binds
is late in a night on today's engine.

**Design (run by the measuring session, which holds the state).** Mature restarts of #560's field as saved at the end of its last leg
(profile and union exactly as #560 left them; `UNION=bits`), alone, its own port, 1,300 s per run, one host for the whole set, base arm
inside. A = `67df2d178ddb` (`TASK_PAYS` 128); B = the same engine with the one literal `__tk('__TASK_PAYS',128)` -> `255`. `tPN` is a
Uint8Array and is incremented only while below the allowance, so 255 never wraps. Decision runs in order A1 B1 B2 A2 A3 B3. A restart
onto another host, or A-arm ticks moving by more than 15% between A runs, voids the runs after it.

**Rule.** SHIP (`TASK_PAYS` 255 under TASKS; `TASK_PAYS=128` restores) if ALL of:
1. **more**: mean(B) >= 1.05 x mean(A) distinct functions added (field-rate `F`, last sample minus first);
2. **not shallower by count**: B's new functions at uncapped grade >= 255 (`ev.z255` summed over universes at the last sample), mean
   over runs, >= 0.95 x A's;
3. **not shallower in total depth**: B's summed uncapped grade of new functions (`ev.zSum`, the same sum), mean over runs, >= 1.00 x A's
   (the depth guard the measuring session asked for: #560's mean grade sat at 0.852x #559's, on its 0.85 line);
4. **no harm to populations**: B's universes under 1,000 alive at the last sample summed over its runs <= A's sum + 3.

If (1) fails: not shipped, the allowance stays at 128, and the doubling line is closed (no counter widening). If (1) holds and (2), (3)
or (4) fails: not shipped, written up. Reported, not gated: mean uncapped grade, ticks, paid/out, `gNew/outs`, payments a creature an
epoch (`legs.py`). If shipped: one fresh-field pair reading `OPEN.n` at 20 minutes (the engine session), and a night (the measuring session).
Past 255 the counter would need widening; that is not proposed here.
