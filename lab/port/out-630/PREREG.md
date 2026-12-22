# #630: TASK_OPENKEEP 1 at the horizon its guard was about — registered before any #630 run

**Why this is a new experiment, and what it departs from.** #628 registered OPENKEEP with an opening guard (inputs held at 1,200 s,
K >= 0.97 A) and wrote "no re-registration of this mechanism on another measure". The guard failed (0.945) and the verdict stands as
recorded. Afterwards I found what the guard had measured. In all six #628 runs every universe that had reached tick 2,000 held seven
inputs and every one that had not held six, in both arms (the opening window is 1,000 ticks). In node K opens at the same ticks as A
(seed 11) or earlier (seed 12) (`d-*`). So the guard read tick speed (K 0.78x the ticks), and the count S, being per real time, already
pays for tick speed. This departs from that sentence of #628 and is written up as a new experiment (template rule 5). The primary
measure does not change (S). The horizon moves to where the guard's concern, a world that widens more slowly per real hour and finds
less later, would show up in S itself, and the guard is replaced by one read per tick. The 20-minute evidence is #628's (3 of 3 pairs,
S 1.72x, summed depth 2.55x) and is not re-run.

**Engines** (frozen copies in the scratchpad, e630): A = engine.html at 04023ab1c2c4 (the shipped 3b26e56399b5 world plus #629's
counter; digests d3c82224 / 09aad8e7 / 1cd4ca31 / 19a9b957). K = the same file with `__tk('__TASK_OPENKEEP',0)` -> 1.

**Stage 1, the phone gate** (`run.sh`): fresh `#long` fields, 1,200 s, alone, within-host pairs, order lA1 lK1, then lK2 lA2.
G1: (S of lK1 + lK2) / (S of lA1 + lA2) >= 0.95. If G1 fails: STOP, defaults stay, OPENKEEP removed.

**Stage 2, two long pairs** (`leg.sh`): fresh default fields (no hash), both arms SIDE BY SIDE (one launch, ports 8971/8972), chained
legs of 1,500 s, 6 legs = 150 minutes, UNION=bits. Pair L1, then pair L2 (new profiles). A pair whose legs ran on different hosts is
reported but judged only on the legs within one host; if fewer than 4 legs of a pair share one host, that pair is rerun.
SHIP TASK_OPENKEEP 1 only if ALL of:
 (L-count) in EACH long pair, cumulative S at the last sample K/A >= 1.10;
 (L-depth) in EACH long pair, summed zSum (slot[12].zSum, all universes, last sample) K/A >= 1.00;
 (L-open, per tick) pooled over both pairs, for each input count k from 7 up that at least 14 of 27 universes reached in BOTH arms:
   the median over universes of the universe's own totalTicks at the first sample holding >= k inputs, K <= 1.10 x A;
 (G1) passed.
Otherwise defaults stay and OPENKEEP is removed.
**Decision table, written before running:** G1 fails -> stop, remove. L-count fails in either pair -> remove (the 20-minute lead does
not last). L-open fails -> remove (K does widen more slowly per tick over hours, which #628 could not see). All pass -> ship, message the
measuring session, and ask for a night of it on the phone world (the user's own field), since a 20-minute phone gate is short.

## RESULT: G1 FAILED, stop. Defaults stay; TASK_OPENKEEP removed.
Q1 lA1 480,160,819 / lK1 303,311,757 = 0.632; Q2 lA2 429,948,877 / lK2 374,156,365 = 0.870; same host each pair. G1 = 0.744 < 0.95.
Stage 2 not run. K is ahead while a phone universe opens (1.53x at 240 s in Q1) and behind once all three are at the 8-input ceiling
(last 480 s of Q1: new per tick ~16k vs ~25k, new per payment 0.33 vs 0.53). Engine after removal: digests unchanged.
