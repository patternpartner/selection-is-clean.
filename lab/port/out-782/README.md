# #782 (model, `bench/deep.c`): can skills go on getting DEEPER where a function is not a table?
A skill rests on 100-260 steps at hour one and hour ten (#773). A table of sixteen inputs counts as noise once it stops compressing, and nearly any circuit of a few hundred steps looks like that; so here a function of 64 inputs is known by 2,048 sampled situations, noise is how often ONE input turned over turns the answer over, and an ask is paid by the steps it needs.
**Found so far (31 Dec).** Paid by steps that matter in at least 2 of 2,048 situations: 440 to 1,530 steps in 1,500 generations. A minimiser (steps replaced by what stands in for them in 8,192 fresh situations) leaves 80 to 210 of them at every age, paid for or not: padding.
Counted only where it matters in 200 of 2,048 (TH=200), what is needed and what is left agree: no padding.
## Written 17:30 UTC, before the long runs
TH=200, CAP=8000, 6,000 generations, seeds 3 and 4, PAY=1 against PAY=0 (the same count, unpaid). Read: median need of what is mastered, mean of the last four lines (generations 5,000-6,000) over that of lines 3-6 (generations 750-1,500).
- PAY=1 rises by 1.5 or more on both seeds AND stands at 1.5 or more of PAY=0: depth can be paid for; next is the minimiser on it at the end, then the engine's circuits.
- Otherwise: closed. Depth is not a matter of what is paid, and steps needed joins the figures not to be tried as pay.
