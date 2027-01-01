# #774 (design, circuits alone): how long is a circuit's memory, and does a longer one let late skills rest on early ones?

#773: of the thousands of steps behind a skill 100-260 matter, the oldest in the last hundredth of the circuit. A circuit works in 16 words and every new
instruction overwrites one, so a word lives about 16 writes. `#729`'s saves show the same quantity rose with words: 4 words 27-30 steps that matter, 16 words 154-182.

- `slow.js` (PATCH): words written with chances from 1 to 1/1024, so some are kept long. First reading: steps that matter 41 and 20 against 75 and 208 (newest skills), 82 and 84 against 167 and 159 (all): SHORTER.
- `wide.py in out`: up to 64 words (six-bit names, 32-bit instructions). At 16 words the same world, save for save (94fd3ee3815e). A 16-word save reads into a wider world.

First reading (h767's leg-2 u0 save, 3 x 2,100 ticks of circuits alone, one seed; steps that matter, two largest kinds):

| words | newest 80 skills | 80 spread over all | reach, newest | mastered in all | levels a held skill | ms a tick |
|---|---|---|---|---|---|---|
| 16 | 75, 208 | 167, 159 | 0.3%, 0.9% | 174,656 | 19.9 | 48 |
| 32 | 682, 640 | 324, 279 | 1.6%, 4.2% | 121,854 | 27.0 | 95 |
| 64 | 1,089, 1,032 | 487, 303 | 5.6%, 9.0% | 121,882 | 27.7 | 200 |

'spread' includes skills from before the change. Distinct functions among the steps ('stones') 300, 235 at 64 against 44, 155 at 16; at 64 the steps are to a larger part repeats of one function.
Whether the skills are harder: ask-kinds, running. A tick is 2x and 4x dearer; the register copies are the suspect.

ask-kinds on the same end states (made in common; grades as a share of a coin flip's times 234):

| | start | 16 words | 32 | 64 |
|---|---|---|---|---|
| kinds not splices, strict | 42,726 | 132,445 | 126,470 | 98,854 |
| summed grade of the new kinds, millions | 1.21 | 3.30 | 4.59 | 3.75 |
| mean grade of kinds that need all 16 inputs | 19.9 | 18.4 | 37.2 | 40.2 |
| kinds asked for and made in common | 36,706 | 108,557 | 73,843 | 59,586 |

So longer memory makes what is new HARDER at one width (twice), about as many kinds at 32 words, fewer of them asked for; 97% of what is new at 32 needs 13 inputs or more.

- `TASK_ASKSLOW` (wide.py): sixteen fast words as today and slow ones after them, each overwritten 2^(1/n) times more seldom. Costs what today's world costs (slow words rarely change). `TASK_ASKRN`: how many words are named. arm.sh runs one arm with both readings.

**Slow words, first design run (same save and seed; gained in 3 x 2,100 ticks over the start; made in common unless said):**

| | today | 16 fast + 10 slow, each half as often (`TASK_ASKREG=32 TASK_ASKRN=26 TASK_ASKSLOW=1`) | 16 + 16, each 0.71 as often |
|---|---|---|---|
| kinds not splices, strict | 89,719 | 184,451 (2.06x) | 119,125 (1.33x) |
| summed grade of new kinds, millions | 2.09 | 7.16 (3.4x) | 5.29 (2.5x) |
| kinds asked for and made in common | 71,851 | 77,520 (1.08x) | 53,610 (0.75x) |
| skills held a creature | 25,200 | 66,400 (2.6x) | 59,200 (2.3x) |
| mean grade, kinds needing all 16 inputs | 18.4 | 37.4 | 42.1 |
| new kinds needing 12 inputs or fewer | 12,540 | 1,230 (0.10x) | 808 |
| ms a tick over the three legs | 48 | 85 | 129 |

The narrow new kinds go (0.10x), as when sixteen inputs came (#734): slow words soon depend on every input. One save, one seed.

**Second universe** (L2-u1, seed 2; gained over the start, slow words against today): kinds not splices, strict 222,512 against 127,763 (1.74x); summed grade 7.36 against 2.90 million (2.5x); skills held 53,200 against 19,300 (2.75x);
asked for and made in common 92,011 against 100,051 (0.92x); new kinds of 12 inputs or fewer 2,566 against 15,356 (0.17x); mean grade of kinds needing all 16 inputs 30.5 against 18.5 (all of them, the old ones included). Kinds of organism of a fortieth or more: 4 against 8 (first universe 5 against 6).
In the whole engine from a leg-8 save the circuits take 31% of a tick in both at the start. A reload of a wide save is THE SAME (45,732 skills), from a real field save; the first such check had started from founders and was void (a simulator's save has no genome).
needs.js on the slow-word saves had not finished in 10 minutes: what stands behind a skill there is a large part of the circuit. Take M=16, KN=1.

**F34 (31 Dec, 05:44-06:48 UTC): line 5 FAILS.** Page peak in leg 3 6,772 MB in B against 3,988 in A (+2,784; 600 allowed, 5,000 at most). Ticks 18,945 against 17,526 (0.925). Nobody under 1,593 alive, every reload whole, nothing thrown. By the rule F35 is not run on this build. The rest of the reading is taken to know whether the memory is worth removing.

**F34 read in full, and the idea closed (31 Dec, 10:15 UTC).** `F34/decide.txt`. Fails: line 5 (memory, since repaired) and 10a (held on one list 1.088, 1.20 needed). Holds, thinly: 1b 1.11, 2b 1.11, 10b 1.003.
`old.js`, deep steps behind new skills that somebody computed at the start: with 2-4 new skills a save A 3.0% and 1.4%, B 50% and 13%; **with 26-40 a save A 4.4% and 5.9%, B 2.5% and 2.1%.** The first was two skills. Nothing rests on older work.
F36 and F37 are NOT run. The gate (line 1 at 1.30, 1b at 0.95) was met, but it said "only if"; 10a failed by a tenth on the same build, and what the pair was for is refuted by the reading above.
The simulator had said the same once scored on one list: under an eighth of noise 0.95 and 1.02, kinds asked for 1.14 and 0.98, where it had said 2.06 and 1.74 on `strict`.
