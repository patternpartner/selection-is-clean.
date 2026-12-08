# #530 - WHEN THERE IS NO ROOM, THE BIRTH GOES TO THE EARNER (`REPL_RANK`)

**The finding (#529-#530).** In a mature 12-input field (#516's `wf2-wfix`, restarted), the array is nearly always full (~1,700 of
1,800), so births wait on a compaction and the free slots went to the first requesters in array order: in node (five inputs, seed 3)
the parents of successful births sat at slot fraction 0.15 and age rank 0.86, with 54,000-153,000 births refused for space per 500
ticks against ~50 for want of store. And 97% of task income overflowed the store's cap (`seen().ev` overflow/income 0.97). So pay
bought nothing once a store was full: creatures whose outputs were 30-60% copies had as many offspring per tick as pure computers
(1.14 against 1.06 per 1,000 ticks). Raising the cap does not change it (cap 8: overflow 0.945; no cap: stores of 115-136, the same
births): the limit is the slots. This is #219's array-order allocation, back under TASKS.

**The change.** `REPL_RANK=1`: birth requests wait for the end of the solo pass; if they outnumber the free slots, the slots go to the
highest recent income (an exponential average of payments, `REPL_RANKT` 100 ticks). Off is byte-identical (`b1632060`, 12-input
`c8803031`). A world under it changes on reload only in who is born next, not in what is saved.

**Design reading (one pair, not a decision).** R1 22.46M new functions on 39,323 ticks; A1 22.99M on 54,982: 0.977x the count, 1.37x per
tick, and the mean formula size of what was new 216 against 118 (and 116-120 in #530's three runs of the default store). Offspring
per 1,000 ticks by copy share: 1.45 (<10%) to 0.37 (>60%), against flat 1.06-1.20 then 0.61 in A1. Node (5 inputs, 4,000 ticks): seed 3
2.3x the count, seed 4 level; copies up 4-5x (a copy is an output equal to a word read this epoch: under selection neighbours compute
the same function).

**Design.** Mature restarts as #524-#528: copies of `wf2-wfix`, alone, port 8962, 1,300 s, union from its chain, base arm inside the
set, one host (a restart onto another host, or ticks per run moving by more than 15% in the A arm, voids the runs after it). A = the
engine as committed (REPL_RANK 0); R = the same engine with REPL_RANK's default 1. Order A1 R1 R2 A2 A3 R3.

**Rule.** SHIP if BOTH: (1) count not worse, mean(R) >= 0.96 x mean(A) distinct functions added; (2) deeper, every R run's mean formula
size of new functions (`D.mean` weighted by `D.n` over the samples after the first) above every A run's. If (1) holds and (2) does not:
not shipped (a count-level change needs a reason). If (2) holds and (1) fails: not shipped, and the trade (depth for count) is written up
for a long-horizon test. Reported beside: ticks, copy share, offspring by copy share, universes under 1,000 alive.
