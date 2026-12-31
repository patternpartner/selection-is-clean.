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
