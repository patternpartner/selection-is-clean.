# #705, model part: IS IT THE SPACE THAT STOPS SKILLS GETTING HARDER? (registered 24 Dec 23:36 UTC; only 60-generation smoke runs of seed 1 seen)
#801 and #802: a world that asks makes creatures that do MORE things and no single harder one. Both tried other ways of putting the asks and failed, and #802 said to stop tuning them. This tunes neither the asks nor the pay.
**The reading**: every ask is a function of eight inputs, 256 bits. Such a function seldom needs more than about a hundred NANDs, and most need far fewer, so the tallest ask seen (17-63 instructions) may already be near the top of what the space holds.
**Two changes to the creature's world** (`bench/asks2.c`; both off, its output is identical to asks.c's)
- WIDER: functions of NI inputs, known by their values at 1,024 points of that space (SW=16), a cost that does not grow with NI.
- REUSE=1: an op that reads back something the creature has already put out in the same run, so a skill can stand on another without doing it again. Four registers otherwise hold everything.
**Design** (seeds 1 and 11, #800's line, GENS=1000, MODE=0): {SW=4 NI=8, SW=16 NI=16, SW=16 NI=32} x REUSE {0, 1}, six arms. Pick the arm with the largest mean TALLEST over tenths 6-10.
**Decision** (seeds 51-56, GENS=2000): the pick, today's (SW=4 NI=8 REUSE=0), and the pick unpaid (MODE=1). The ruler is TALLEST, as in #802: the most instructions any one ask of the best creature needs, by knock-out.
- HARDER THINGS, AND GOING ON: mean TALLEST of tenths 8-10 at least 1.2x tenths 3-5 on 5 of 6 seeds (what #802 asked and got on 0 of 6), at least 1.5x today's over tenths 8-10 on 5 of 6, and creatures still do at least 10 things.
- Pass: the engine's circuits get the picked space, as #704's successor, in its own registered field pair (skills only; the world of words is not touched). The claim would then be skills that grow in number AND in depth.
- Fail on "going on" but 1.5x taller: the space was one lid and there is another; say what the height was and look at it once more with the points doubled (SW=32), then stop.
- Fail on both: the space is not what holds it. Height is closed for this design and #704's claim stays "more, not harder".
