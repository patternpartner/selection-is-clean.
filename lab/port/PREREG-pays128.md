# #546 - 128 PAYMENTS AN EPOCH IN A MATURE FIELD (`TASK_PAYS` 128, was 64)

**The finding that predicts it.** The measuring session's #559 night on #545's engine (`ln11.jsonl`, read per leg by the
mature-set reader): payments per creature per epoch rose 27 -> 49 by leg 4 and 57-60 from leg 11 to the end, against an allowance
of 64, while outputs per creature-tick kept rising (1.39 -> 2.78). The night before #545 (`ln10.jsonl`, allowance 32) read
27-30 against 32: the same shape, one doubling up. #545's mature set ran B (64) at 44 a creature an epoch over 1,300 s, so the
allowance already binds for part of a mature population inside the design's window. #473 (no limit at 2, a young field) halved
size 17+, so the guard on a COUNT of deep functions stays.

**Design.** As PREREG-pays64.md: mature restarts, copies of `wf2-wfix`, alone, port 8962, 1,300 s, union from its chain, base arm
inside the set, one host (`uname -r` 6.18.44-fc-v1422; a restart onto another host, or A-arm ticks moving by more than 15%, voids
the runs after it). A = the engine as committed (`TASK_PAYS` 64, engine sha1 `af46763f4797`); B = the same engine with its default
128 (one literal). Decision runs in order A2 B2 B3 A3 A4 B4. No design pair was run; the night above is the design reading.

**Rule.** SHIP (`TASK_PAYS` 128 under TASKS; `TASK_PAYS=64` restores) if ALL of:
1. **more**: mean(B) >= 1.05 x mean(A) distinct functions added (field-rate `F`, last sample minus first);
2. **not shallower by count**: B's new functions at uncapped grade >= 255 (`ev.z255` summed over universes at the last sample),
   mean over runs, >= 0.95 x A's;
3. **no harm to populations**: B's universes under 1,000 alive at the last sample summed over its runs <= A's sum + 3.

If (1) fails: not shipped, default unchanged, and the allowance is not doubled again on night evidence alone (a binding mean is
then not a sign the limit costs anything). If (1) holds and (2) or (3) fails: not shipped, written up.
Reported, not gated: mean uncapped grade, ticks, paid/out, gNew/out, payments a creature an epoch.
If shipped: one fresh-field pair reads `OPEN.n` at 20 minutes beside it, and the measuring session is asked for a night.
`tPN` is a Uint8Array: 128 fits; anything past 255 would wrap and is not proposed here.
