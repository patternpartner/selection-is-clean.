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

## Amended 25 Dec 00:06 UTC: design seen, no decision run seen
- **Design (#806, seeds 1 and 11)**, mean TALLEST over tenths 6-10: REUSE=1 with 8 / 16 / 32 inputs 121 / 72 / 48; REUSE=0 27 / 17 / 9. The reading above is WRONG as stated: a wider space makes skills less tall. The pick is SW=4 NI=8 REUSE=1.
- **TALLEST cannot carry the claim alone.** It counts how much of its program an ask leans on. With reuse a roundabout chain counts in full, whatever simple function comes out of it (a 60-generation run: 20 instructions under a function of grade 2). So
  `asks2.c` now also prints the GRADE of what is done: the engine's own measure of a function, read from its truth table and blind to the program (a coin flip is 234). Output otherwise unchanged (md5).
- **HARDER THINGS now needs both**, on the hardest grade done by a tenth of the living: mean of tenths 8-10 at least 1.2x tenths 3-5 on 5 of 6 seeds, and at least 1.5x today's (SW=4 NI=8 REUSE=0) over tenths 8-10 on 5 of 6; beside the two TALLEST lines and
  the ten things. TALLEST passing and grade failing means longer ways round to easy things: a fail, and said so.

## RULED 25 Dec 00:18 UTC (#806, seeds 51-56): FAILS. Height is closed for this design; #704's claim stays "more, not harder"
- Tallest: going on 3 of 6 (5 needed), 1.5x today's 6 of 6. Grade: going on 3 of 6, 1.5x today's 3 of 6. Does at least ten: 6 of 6 (57-81, today's 106-114).
- **The unpaid arm settles what TALLEST reads**: with nobody paid, REUSE=1 climbs as tall as the paid pick (81-170 against 96-151) while its functions grade 0-2. Chain length, not height. #801 and #802 were ruled on labels and TALLEST; both failed anyway, so no ruling changes.
- By grade the hardest function a tenth of the living do sits at 12-32 of a coin flip's 234, flat from the third or fourth tenth, in both arms.
- The branch "1.5x taller, look once more with SW=32" is not taken: it was meant for height, and what passed at 1.5x is chain length.
