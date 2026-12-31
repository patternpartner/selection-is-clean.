# #782 (model, `bench/deep.c`): can skills go on getting DEEPER where a function is not a table?
A skill rests on 100-260 steps at hour one and hour ten (#773). A table of sixteen inputs counts as noise once it stops compressing, and nearly any circuit of a few hundred steps looks like that; so here a function of 64 inputs is known by 2,048 sampled situations, noise is how often ONE input turned over turns the answer over, and an ask is paid by the steps it needs.
**Found so far (31 Dec).** Paid by steps that matter in at least 2 of 2,048 situations: 440 to 1,530 steps in 1,500 generations. A minimiser (steps replaced by what stands in for them in 8,192 fresh situations) leaves 80 to 210 of them at every age, paid for or not: padding.
Counted only where it matters in 200 of 2,048 (TH=200), what is needed and what is left agree: no padding.
## Written 17:30 UTC, before the long runs
TH=200, CAP=8000, 6,000 generations, seeds 3 and 4, PAY=1 against PAY=0 (the same count, unpaid). Read: median need of what is mastered, mean of the last four lines (generations 5,000-6,000) over that of lines 3-6 (generations 750-1,500).
- PAY=1 rises by 1.5 or more on both seeds AND stands at 1.5 or more of PAY=0: depth can be paid for; next is the minimiser on it at the end, then the engine's circuits.
- Otherwise: closed. Depth is not a matter of what is paid, and steps needed joins the figures not to be tried as pay.

**The long runs (17:22-17:50 UTC)**: the registered line passed (paid 2.0x and 1.8x its early figure, 8 times the unpaid) **on the wrong ruler.** The minimiser, then taught to work on circuits that have dropped steps (it now uses the world's own situations, so it errs low), leaves 30 to 150 steps at every age, with no rise in 5,000 generations: `g-*.txt`. CLOSED: paying for steps needed buys padding, and where padding cannot pay it buys about twice a small fixed depth.
**What does set the depth** (nothing paid for it, PAY=0; steps left after the minimiser, line after line): working memory of 4 words 5; 16 words 30-130; 64 words about 500 (`h-*`, 2,048 situations). With 16,384 situations (`j-*`): 16 words 116 61 111 132; 64 words 535 1,175 1,827 at generations 300, 600, 900 and rising; 256 words 72 431 871 1,427.
So two CAPACITIES: what a circuit can keep in hand, and how finely the world tells functions apart. At sixteen inputs (whole tables, `i-*`) 30 steps read 1% of a coin flip's decision diagram, 400 steps 30%: the engine's line at a quarter of noise is itself a limit on depth, and its 16 words another. It may be why #774 (ten more words, the line kept) gave "longer chains, nearer noise" and no more depth.
## Written 18:23 UTC, before the next runs (16,384 situations, seed 5, 900 generations, line every 150)
K1 64 words, 16 inputs. K2 64 words, 64 inputs, parents at random (SHUF=1). K3 as K2 but selected. K4 32 words, 16 inputs. Read: steps left after the minimiser, mean of the last two lines.
- K1 at 400 or more: the engine can have it with the tables it has: 64 words and a noise line that counts turned-over inputs go into the circuits' simulator next. K1 under 200: it needs more inputs than a table can hold, and the simulator must change what a word is.
- K2 at under half of K3: the depth rests on selection. Otherwise it comes by itself with length, and the claim it could carry is weaker: said so.

**K runs, looked at when at generation 450 (18:36 UTC; the registered reading, at 900, follows)**: K1 677 steps, K4 368, K3 809, K2 (random parents) 25 at generation 900. Both lines met: the engine may have it with whole tables of sixteen inputs, and the depth is selected.
**Where the engine stands** (`dump.js` writes the steps behind an organism's skills, `small.c` makes them few): #767's u0 at leg 2: 17,832 steps behind a newest skill, 85 left (middle half 74-99); at leg 8: 64,404 behind, 85 left (65-122). Flat, as #773 said of the ones that matter.
`wide.py`: TASK_ASKREG up to 64 (instructions of 22 bits) and TASK_ASKFLIP, the noise line by turned-over inputs. At the defaults the same saves bit for bit, from L2-u0 and from a world that has forgotten (f780 L10-u0), two legs of 200 ticks with a reload.
## Written 18:37 UTC, before the engine's circuits run alone (ask-sim.js, from #767's L2-u0, 3 legs of 1,500 ticks with reloads)
A today. B TASK_ASKREG=64 TASK_ASKFLIP=20. C only 64 words. D only the flip line. Read `small.c` on the newest skills of the two largest kinds after each leg.
- B at 1.5 times A or more after leg 3 and rising from leg 1: longer runs, three universes, then a registered field pair, with cost and memory first.
- B under that: say which of what the model leaves out holds it, or close it.
- C and D say whether both are needed; the one that is not is left out.

**The four arms** (newest skills, steps nobody can take away, after legs 1, 2, 3; `small.c` now counts a forgetful circuit's start words as given): A 40, 63, 96. B 1,550, 1,832, 1,357. C 592, 1,198, 604. D 76, 60, 43. So the 16 words were what held depth, the noise line only on top of that. B is 14 times A but does NOT rise after leg 1: the second half of its line fails. It is a level that memory sets, as far as three legs show.
Not noise (`noise.js`: size over that of a random table of the same span and share of yes): A .09, B .33-.44, C .19-.23 (today's line kept). Cost, circuits alone: twice the time a tick, and 0.8 of the asks mastered.
## Written 19:33 UTC: is it level, and is the table the ceiling?
1. B and C on for four more legs from their third, read on six kinds, four skills each. Level if legs 6-7 are within 1.3 of legs 1-3.
2. The model, 16,384 situations, 64 words, P=200 CAP=15000, to 3,000 generations: 16 inputs against 64. If 16 levels off and 64 goes on (last third over middle third 1.3 or more against under 1.15), the table is the ceiling, and the engine's circuits should know a function by sampled situations (#732 again, with memory). If both level off, depth has a ceiling I have not found.

**Answer (20:05 UTC)**: LEVEL, both, and not the table. B on: 1,498 1,475 1,511 1,145; C on: 842 701 650 782 (legs 4-7, 24 skills of six kinds; every line's middle one). C's older skills deepen too (even: 63 48 114 / 169 616 405 244). The model to generation 1,800: 16 inputs 450 962 1,366 1,709 1,495 1,518; 64 inputs 484 1,041 1,600 2,080 1,889 1,895. **How many steps a new skill can rest on is a level, and words in hand set it**: 4 words 5, 16 about 100, 64 about 1,500 (700 under today's strict noise line).
The flip line is left out from here: 64 words under today's line (C) already do it, and what they make is 0.19-0.23 of noise against B's 0.33-0.44.
Cost: the extra time is in grading candidates (deep tables take long to size), not in running circuits.
## Written 20:04 UTC: does more memory go on raising it, and is it so in the other universes?
From #767's leg 2, legs of 1,500 ticks, today's noise line. R256 and R128 on u0 (TASK_ASKPOOL 64 for room); C on u1 and on the collective; A on both after. Read as before at legs 2-4.
- u1 and collective at 64 words 3 times A or more, both: it is general, and goes to a field pair. Else it is one universe's, and no field.
- 128 and 256 above 64's 700 by 1.5 and 2: depth follows memory as far as I can pay for it, and the next design is a world that opens its own words as it opens its own inputs. If not: 64 is enough, and the noise line holds what is left.

**Read at 20:35 UTC.** 64 words in the other universes, legs 1-3: u1 608 900 810; collective 566 712 878. General. (A there is still running.)
**But what it costs** (`ask-kinds.js` on u0 after leg 3, C over A): new kinds under a quarter of noise 66,935 / 93,877 = 0.71; under an EIGHTH 22,395 / 64,916 = 0.34; held 0.72; mean grade 36.4 / 23.6. The skills went up against the noise line, the drift #652 and #679 undid in the words' world. A function of sixteen inputs needs about 4,000 steps when it is a coin flip, so 700 steps at a fifth of noise and 80 at a tenth are partly one fact. A field pair with a guard on structured kinds would fail, so none is run on C.
## Written 20:34 UTC: is there depth far from noise?
C8: 64 words, TASK_ASKNOISE=8. A8: 16 words, TASK_ASKNOISE=8. u0 from leg 2, three legs.
- C8 three times A's depth or more AND its kinds under an eighth of noise at least A's (64,916): a field pair, C8 against today.
- Depth but fewer such kinds, or no depth: closed as understood. Words in hand set how deep a new skill can be, and past what sixteen words give, a table of sixteen inputs has no room for depth that is not near noise. TASK_ASKREG stays 16.

## Ruled 31 Dec 2026, 20:50 UTC: CLOSED AS UNDERSTOOD
C8 on u0, legs 1-3: 263, 184, 256 steps (A8 19, 46, 50; A 40, 63, 96). Its new kinds under a quarter of noise 93,035 (A 93,877), under an eighth 30,998 (A 64,916; A8 75,991). Depth, but half as many kinds far from noise: the second line. TASK_ASKREG stays 16.
A line of an eighth did not keep what is made under an eighth: the line is read on an ask as it stands, and a function that is near noise only where some input says yes has half its share. The reader takes such gates off first.
A on u1: 44, 31, 55; on the collective 53, 87, 25. Kinds on u1 after three legs, C over A: 0.66 under a quarter, 0.40 under an eighth.
128 words, leg 1: 436; past that, and at 256, the minimiser did not finish in 150 s a save: not known.
