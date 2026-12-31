# #774 (design, circuits alone): how long is a circuit's memory, and does a longer one let late skills rest on early ones?

#773: of the thousands of steps behind a skill 100-260 matter, the oldest in the last hundredth of the circuit. A circuit works in 16 words and every new
instruction overwrites one, so a word lives about 16 writes. `#729`'s saves show the same quantity rose with words: 4 words 27-30 steps that matter, 16 words 154-182.

- `slow.js` (PATCH): words written with chances from 1 to 1/1024, so some are kept long. First reading: steps that matter 41 and 20 against 75 and 208 (newest skills), 82 and 84 against 167 and 159 (all): SHORTER.
- `wide.py in out`: up to 64 words (six-bit names, 32-bit instructions). At 16 words the same world, save for save (94fd3ee3815e). A 16-word save reads into a wider world.
