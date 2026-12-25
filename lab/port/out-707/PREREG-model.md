# #707 — WHAT ENDS THE GROWTH OF #704's CIRCUITS? COPYING ERRORS (model part; registered 25 Dec 2026 before any decision seed)

Every arm of #706 levelled off near 90 things a creature. At birth each instruction is rewritten with odds 0.008 (`ASK_MU`, in the engine and the model alike), so a circuit of 600 instructions gets about five rewrites a birth, two of them in the part that works.
Skills are lost as fast as they are found: a mutation-selection balance. I set that number in #701 and never varied it.

## Design (seeds 1 and 2, seen; `asks2.c`, 1,000 generations, TOUR=7)
| arm | things a creature does at 100, 200 ... 1,000 generations (seed 1) |
|---|---|
| today, 0.008 | 41 56 66 74 81 85 87 90 86 89 |
| a tenth, 0.0008 | 45 77 103 127 145 167 183 197 205 213 |
| none | 36 66 92 121 140 165 184 199 207 206 |
| each creature inherits its own error rate (steps of .2) | 41 72 106 127 149 169 190 206 225 232: selection takes it to under a hundredth by itself |
| the same gene also rules insertions, deletions and duplications | 32 53 72 84 94 108 108 108 108 108: **creatures evolve to stop changing, and evolution ends** (seed 2: 102) |
The inherited rate does no better than a number set by hand, so it is not wanted. **And a rate a population sets for itself is set for the next birth, not for the next thousand**: with everything under the gene it goes to nought.

## Decision: seeds 71-76, 500 generations (a night in the engine), 0.008 against 0.0008
P=1700 EV=1 M=512 CAPL=4000 INS=.2 DEL=.1 DUP=.05 R=4 TOUR=7 GENS=500, ten reports.
1. A creature does at least 1.3x as many things over reports 8 to 10, on 5 of 6 seeds. 2. Still going: report 10 at least 1.1x report 7 in the new arm, on 5 of 6. 3. The hardest thing a tenth of the living do grades at least 0.8x as high (reports 8 to 10, mean over seeds).
All three: the same change in the phone world, from one saved field, registered on its own. Any fails: recorded, the engine keeps 0.008.

## RULED 25 Dec 2026 (`decision.txt`): ALL THREE HOLD
Line 1: 2.05 1.68 1.59 1.67 1.31 1.62 (6 of 6). Line 2: 1.21 1.31 1.28 1.30 1.30 1.31 (6 of 6; today's arm 1.12-1.27). Line 3: 1.07. The engine pair is registered in `PREREG.md`.
