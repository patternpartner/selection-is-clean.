# #538 - THE SIMILARITY AND AMPLITUDE-PREDATION SCAN UNDER THE COMPUTING CORE (`ENTROPY_SCAN`)

**The finding.** In a mature field (`field-phase.js`, #535) `applyEntropy` is 12.6% of a universe's loop, nearly all of it one scan:
for every creature, every neighbour in the 3x3 grid cells is compared in trait space, a similar neighbour costs amplitude (LEAP 12) and
a distant weaker one is preyed on for amplitude (LEAP 14). Under the shipped TASKS world amplitude does not kill (`STORE_DEATH`; only
starvation's -1e6 does) and births are paid from the store and ranked by income (#530). #514's "predation" was `REPL_PREY` (the store
drain), not this. Node, 12 inputs, seeds 11-12, 4,000 ticks: with the scan off 0.96x and 0.99x the new functions per tick, on ticks
about 1.25x faster.

**The change.** `ENTROPY_SCAN=0` skips the scan. 1 is byte-identical (`6907fbeb`). Tested default: 0.

**Design reading (not a decision).** One mature pair (copies of `wf2-wfix`, 1,300 s, alone, `v1362`, after a container restart): scan
on 31.00M on 50,781 ticks, uncapped mean grade 798; scan off 38.58M on 63,722 ticks, 851, one universe under 1,000 alive (none in A).

**Design.** Mature restarts as #524-#534: copies of `wf2-wfix`, alone, port 8962, 1,300 s, union from its chain, base arm inside the
set, one host (a restart onto another host, or A-arm ticks moving by more than 15%, voids the runs after it). A = the engine as
committed (`ENTROPY_SCAN` 1); B = the same engine with its default 0. The design pair does not count. Decision runs in order
A2 B2 B3 A3 A4 B4.

**Rule.** SHIP (under TASKS; a world without TASKS keeps the scan) if ALL of: (1) more, mean(B) >= 1.05 x mean(A) distinct functions
added; (2) not shallower, mean uncapped grade of new functions (`ev.zSum/ev.zN` summed over universes at the last sample) of B's runs
>= 0.95 x A's; (3) no harm to populations, B's universes under 1,000 alive at the last sample summed over its runs <= A's sum + 3.
If (1) fails: not shipped and the knob is removed. If (1) holds and (2) or (3) fails: not shipped, written up.
