# #682: is anything better one step away? (registered 22:15 UTC, after three trial runs on the 63-minute save with unselected parents)
#681: universe u1 stopped improving between 48,000 and 59,500 ticks. Either single births no longer produce anything better (a PEAK), or they do and it is not kept
(selection or time). `mutants.js`: one parent from the top quarter of earners, 60 distinct one-birth mutants and 24 unchanged copies, 10 creatures each, in the running
population of the save, 250 ticks; income per creature-tick against the mean unchanged copy. Better = above 1.05 AND above that run's 1 + 2 sd of the unchanged copies.
u1 at 20,414 / 36,258 / 48,359 / 59,535 ticks, six parents each (360 mutants a save); collective and u0 at 31,000, three parents each. The same count over the unchanged copies is the floor.
- PEAK: the better share at 59,535 is at or below the floor + 1 point, and at 20,414 at least 2x that. Next: something that moves the target, or bigger steps (recombination).
- NOT KEPT: at 59,535 still at least 5% better. Next: why selection does not keep them (births, drift, runs too short).
- Else FEWER: report the trend, no design follows.

## RESULT: NO VERDICT by the rule (better one-birth mutants: 0/360, 2/360, 1/360, 0/300 at 20k, 36k, 48k, 60k ticks; floor 2 of 432)
Better single births are rarer than about 1 in 300 at every age, the fast hour included; 60 mutants a parent cannot see the change with age. 4-10% of one-birth changes are fatal.
## WHAT DID SAY SOMETHING: a creature's throughput has a ceiling, and every old field sits on it
A word can be new only if an instruction changed it, and each payment needs an OUTPUT, so about one payment per two steps is the most a program can do. Paid outputs per step:
| | leg 1 | 2 | 3 | 5 | 8 | 11 | 20 |
|---|---|---|---|---|---|---|---|
| old pay, #586 (u0/u1/coll) | .13/.21/.09 | .26/.33/.26 | .33/.38/.35 | .36/.41/.36 | .40/.42/.40 | .42/.43/.40 | .39/.43/.39 |
| new pay, #590 | .12/.15/.13 | .27/.28/.26 | .30/.34/.40 | .36/.44/.41 | .43/.45/.43 | .43/.39/.40 | running |
#681's field: .10-.13 at leg 1 to .46/.44/.42 at leg 9. The commonest program of u1 at 63 minutes already spends a third of itself on OUTPUT.
**So most of what #681 measured as adaptation is programs learning to say more per step, and it ends where the instruction set ends it.** (The bound is about, not exactly, a half: a word said
twice can be paid twice, at a falling price.) A second axis, what each payment is worth, is indexed to the population's mean and hardly moved.
