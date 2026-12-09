# #545 - SIXTY-FOUR PAYMENTS AN EPOCH IN A MATURE FIELD (`TASK_PAYS` 64, was 32)

**The finding that predicts it.** The measuring session's #557 night (`ln9.jsonl`): outputs per creature-tick rose 1.20 -> 1.73 over the
night, about 86 outputs a creature an epoch, and paid/out fell to 0.354, about 30.6 payments a creature an epoch, against an allowance of
32 (#485). A creature over its allowance sends a NEW word to the ground unpaid and uncounted (`engine.html`, `TASK_GNEW` branch), and by
the night's end 0.33 of all outputs were such words (`ev.gNew`). The allowance set in #485 now binds.

**Design reading (does not count).** Mature restarts (copies of `wf2-wfix`, alone, 1,300 s, `v1362`), same day:

| run | engine | new functions | ticks | mean uncapped grade | new at grade >= 255 | zSum |
|---|---|---|---|---|---|---|
| c539/A1 | shipped (32) | 40.51M | 64,050 | 938 | 33.43M | 40.1e9 |
| c539/B1 | shipped world, pair loop skipped (#539, 1.018x) | 41.24M | 64,276 | 938 | 34.85M | 41.4e9 |
| c545/B1 | 64 | 50.17M | 57,168 | 784 | 41.25M | 42.5e9 |

The rule written before that pair said "1.05x on count and a mean grade at least 0.95x earns a set". The mean guard failed (0.835x)
while the COUNT of deep functions rose 1.21x. #485 already says a mean is not a count, so the mean was the wrong guard. This file is a
NEW experiment with the guard on a count, written after seeing that pair, and that pair does not count toward it.

**Design.** Mature restarts as #524-#538: copies of `wf2-wfix`, alone, port 8962, 1,300 s, union from its chain, base arm inside the set,
one host (a restart onto another host, or A-arm ticks moving by more than 15%, voids the runs after it). A = the engine as committed
(`TASK_PAYS` 32, engine sha1 `03513796c8f1`); B = the same engine with its default 64. Decision runs in order A2 B2 B3 A3 A4 B4.

**Rule.** SHIP (`TASK_PAYS` 64 under TASKS; `TASK_PAYS=32` restores) if ALL of:
1. **more**: mean(B) >= 1.05 x mean(A) distinct functions added (field-rate `F`, last sample minus first);
2. **not shallower by count**: B's new functions at uncapped grade >= 255 (`ev.z255` summed over universes at the last sample), mean over
   runs, >= 0.95 x A's;
3. **no harm to populations**: B's universes under 1,000 alive at the last sample summed over its runs <= A's sum + 3.

If (1) fails: not shipped, knob default unchanged. If (1) holds and (2) or (3) fails: not shipped, written up.
Reported, not gated: mean uncapped grade, ticks, paid/out, gNew/out. **Not seen by this design**: opening speed in a fresh field (#475
found eight payments delayed opening, #476 found the delay cost nothing at 20 minutes); if shipped, one fresh-field pair reads `OPEN.n`
at 20 minutes and is written up beside it.
