# #785: kinds that live on each other's work
Open since #752/#778: the kinds do not touch each other but for room. #715 let four regions read each other's things off shelves (a model, asks made of two known things at random): they came to lean on each other for 28-39% and gained nothing, and I closed it on the number of things done. That was the wrong ruler for this question, and three things have changed since: asks are made of what a living circuit holds (#720), new parts go in where they count (#722), and a world has a fixed size (#780).
New in `asks2.c`: an ask made of what a circuit holds sees the shelves it reads; `SPIN`: that share of the new NANDs comes with a shelf read. A shelf empties when fewer than 5% of its makers still make the thing. DAG=1 as before: a skill counts only if everything read on the way to it was first done before it was, so nothing is kept alive by those who read it and hand it back.
**First look** (1,200 steps, two seeds): held 1,199 and 1,234 without; 1,169 and 552 with (the second had 792 at step 800: something fell over). With the shelves shut 10 and 27 of those are left. CORE (made in common, gates off, under half of noise) 2,759 and 2,763 without, 3,959 and 3,701 with, and the mean grade of those 33 and 29 against 62 and 54.
**What I must not believe yet**: a skill needs the last hundred steps, and one step in thirty reads a shelf, so "97% lean" is nearly mechanical; and harder may be nearer noise.
## Written 21:22 UTC, 31 Dec 2026, before the controls
3,000 steps, ten readings, seeds 3 and 4: none (BUY=0); others' things (BUY=1); the region's OWN things (BUY=2: a library, nobody else needed); others' things with their inputs dealt again (BUY=3: as hard, made by nobody).
- WORTH BUILDING if on both seeds BUY=1 keeps, from its fifth reading on, 0.9 or more of BUY=0's CORE functions under a QUARTER of noise, AND falls like seed 2's are made good (held at the last reading at least 0.7 of the highest reading).
- What it is worth it for is the kinds mattering to each other, not a count. If BUY=2 does the same or better on the count, the gain is a library's and is written as that.

**Ruled 21:31 UTC: FAILS as written.** Under a quarter of noise, others' things over none, readings 5 to 10: seed 3 1.09 0.85 0.80 0.74 0.72 0.70, seed 4 0.83 0.75 0.66 0.71 0.66 0.67. (Not counted in it: functions of under five inputs, 196 and 500 against 2,957 and 2,048, so the plain world is also the one with more simple things.) What there is more of lies between a quarter and a half. Seed 4 lost half of its skills at step 1,800 and was making up for it (0.62 of the plain world's at the end).
**But the model asks for anything under HALF of noise and the engine, since #729, for things under a QUARTER.** I had not noticed before the run. That is another experiment, with seeds not seen:
## Written 21:31 UTC: the engine's line (NZL=4), seeds 5 and 6, arms none, others', own
- WORTH BUILDING: at readings 5 to 10, both seeds, BUY=1 over BUY=0 0.9 or more both in functions under a quarter of noise (those of few inputs in it) and in skills held. Else closed.
- Beside it: what a shelf's loss drags along (skills lost in one look, the largest), whether BUY=2 does as well.
21:40 UTC: the first start of this ran at the old line (NZL was compiled in and not set); stopped at seed 5, kept as `c2-line2-by-mistake.txt` (it says what seeds 3 and 4 said: seed 5 with others' things held 795 against 2,504 or more). Seeds 5 and 6 have been seen at that line only. Started again with NZL=4.

## Ruled 22:00 UTC, 31 Dec 2026: CLOSED
At the engine's noise line, others' things over none, readings 5 to 10:
| | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| seed 5 under a quarter of noise | 0.92 | 0.93 | 0.95 | 0.93 | 0.94 | **0.33** |
| seed 5 held | 0.91 | 0.93 | 0.95 | 0.91 | 0.92 | **0.13** |
| seed 6 under a quarter | **0.79** | 0.80 | 0.80 | 0.80 | 0.81 | 0.82 |
| seed 6 held | 0.88 | 0.92 | 0.94 | 0.95 | 0.96 | 0.98 |
- The kinds do come to need each other, for nearly all they do (the shelves shut: 45-94 skills left of 1,300-2,800), and it costs them 5 to 20 in a hundred of what they would do alone.
- **And it falls over.** In six of the nine runs with others' things or things as hard (seeds 2, 4, 5 and 5 again; 3 and 4 of the scrambled sort) a universe lost a third to nine tenths of its skills between two readings. Shelves are emptied when their makers stop making the thing; I take it that thousands of skills rested on some old easy one, worth next to nothing to those who make it, but I did not look which. Where the run went on, it climbed again at about the old pace (seed 4, both: past its old highest within 1,500 steps).
- **What looked like the gain was not the others.** Things as hard that nobody made (inputs dealt again, BUY=3) gave the same harder functions as the others' own.
- Seed 6 never got past easy functions with or without; seed 5 did only with. Two seeds are not a direction, and here they are two different worlds.
Not to be tried again without a way for those who need a thing to keep its makers at it.
