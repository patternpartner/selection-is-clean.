# #706 — CAN A UNIVERSE HOLD MORE THAN ONE KIND? (model part; registered 25 Dec 2026, before any decision seed was run)

#697: every universe is one kind of creature, and two kinds together find exactly the sum of their parts: there is no second job. "Do not build a diversity keeper before the world has something for a second kind to do."
The asking world (#704) does have different things to do. Today every skill counts its level whoever else has it, so the best collection wins everywhere. Here a skill counts for more when few have it: level x (share of the living who do it + 0.02)^-RAR.
A parent is still the most able of seven drawn at random (the engine's `askPick`).

## Design (seeds 1-3, seen; `asks2.c`, 1,000 generations, a night in the engine is several hundred)
RAR=0 (today) one line always. RAR .5 and 1: 4 to 8 lines, each creature does a third or less of today's 90. RAR .25: 2 to 5 lines, two thirds of today's. RAR .2: .65 to .9. **RAR .15: as many skills a creature as today, and about two lines from the middle on.**
Unpaid (MODE=1) also keeps many lines (15 to 19), with nothing between them (0 to 4 things done alone), so lines alone are no evidence.

## Decision: seeds 61-66, arms RAR=0 / RAR=.15 / RAR=.15 SHUFR=1 (each ask takes another's share: pay as uneven, tied to nothing) / MODE=1
P=1700 EV=1 M=512 CAPL=1000 MU=.002 INS=.2 DEL=.1 DUP=.05 R=4 TOUR=7 TH=.02 GENS=1000; ten reports, means over reports 5 to 10. "Lines" = effective number of ancestors, of those living a hundred generations earlier.
1. **KINDS**: RAR=.15 holds at least 1.5 lines on 5 of 6 seeds, RAR=0 and SHUFR at most 1.2 on 5 of 6.
2. **DIFFERENT JOBS**: of the two largest lines, the one with fewer has at least 10 things that half its creatures do and half the other's do not (0 where there is no second line of 5%), on 5 of 6.
3. **FREE**: a creature does at least 0.93x as many things as RAR=0 (reports 8 to 10), and the universe (things at least 1% do) at least 0.95x, each on 5 of 6.

All three: an arm in the phone world from one saved field, with the same questions, registered on its own. Any fails: recorded, nothing built, and no other RAR is tried on these grounds.
What it would NOT show: that kinds need each other, that their number grows, or that the words get richer.

## RULED 25 Dec 2026 (seeds 61-66, `decision.txt`): FAILS on line 3. Nothing built
| seed | lines, paid / today / shuffled | done alone by the smaller line | a creature does, x today | the universe does, x today |
|---|---|---|---|---|
| 61 | 2.03 / 1.15 / 1.00 | 17.5 | 1.003 | 1.06 |
| 62 | 2.03 / 1.10 / 1.13 | 21.8 | 0.906 | 0.98 |
| 63 | 2.45 / 1.00 / 1.00 | 20.7 | 0.873 | 1.31 |
| 64 | 2.45 / 1.00 / 1.00 | 23.8 | 0.744 | 1.23 |
| 65 | 1.92 / 1.00 / 1.00 | 17.5 | 0.974 | 1.60 |
| 66 | 2.43 / 1.00 / 1.00 | 21.0 | 0.836 | 0.83 |

1. KINDS holds, 6 of 6, and only where a skill's own rarity pays. 2. DIFFERENT JOBS holds, 6 of 6. 3. FREE fails: 2 of 6 on what a creature does (5 needed); the universe line alone holds, 5 of 6.
The three design seeds had read 0.98-1.03: three seen seeds did not see a cost of about a tenth. Fewer things each is what division of labour is, so the line may have asked for the wrong thing, but it was mine, it was set first, and it is not re-drawn now.
