# #534 - DEATH BY INCOME AS WELL AS BIRTH (`REPL_CULL`)

**The finding.** Under #530 a birth goes to the highest recent income when requests outnumber free slots. In a mature 12-input
node world (`probe-turnover.js`, seed 11) about 1,250 creatures request a birth at each pass against about 20 free slots, and
deaths are by age alone: the dying earn MORE than the living (mean recent income 46-55 against 36-40; 41-44% of deaths in the
top income quartile). So selection acts on the birth side only, and old age removes the best earners as often as anyone.

**The change.** `REPL_CULL=q` (per mille): at each compaction (every 45 ticks) that follows a pass which refused births for
space, the q/1000 of the living with the lowest recent income (`rScore`, #530's average), among those at least `REPL_CULLA`
(100) ticks old, die (no draws). 0 is byte-identical (`6907fbeb`; `REPL_RANK=0` `b1632060`). Tested default: q = 50.

**Design readings (not decisions).** Node, 12 inputs, seeds 11 and 12, 6,000 ticks: new functions 1.25x and 1.37x per tick at
q 50 (1.35x, 1.42x at q 150, which ticked slower). One mature pair (B1 cull 50, A1 shipped, same container, `v1362`): 28.83M
against 27.23M new functions (1.059x) on 38,060 against 45,554 ticks; uncapped mean grade of what was new 892 against 786.

**Design.** Mature restarts as #524-#530: copies of `wf2-wfix`, alone, port 8962, 1,300 s, union from its chain, base arm inside
the set, one host (a restart onto another host, or A-arm ticks moving by more than 15%, voids the runs after it). A = the engine
as committed (`REPL_CULL` 0); B = the same engine with `REPL_CULL`'s default 50. The design pair above does not count. Decision
runs in order A2 B2 B3 A3 A4 B4.

**Rule.** SHIP if BOTH: (1) more, mean(B) >= 1.03 x mean(A) distinct functions added; (2) not shallower, the mean UNCAPPED grade
of new functions (`ev.zSum/ev.zN` summed over universes at the last sample) of B's runs >= 0.95 x A's. If (1) fails: not shipped
(the knob stays off, removed if mean(B) < mean(A)). If (1) holds and (2) fails: not shipped, written up as #473's trade.
Reported beside: ticks, copy share, universes under 1,000 alive (a B run with more depleted universes than every A run is named).
