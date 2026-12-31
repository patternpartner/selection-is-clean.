# #773's needs.js on G's saves (measuring session, 31 Dec ~03:55 UTC). x768.html, M=60 KN=2, the 'even' set, medians.
| leg | universe | kind | circuit length | steps that matter | deep | all behind | reach (share) | reach in instructions |
|---|---|---|---|---|---|---|---|---|
| 8 | u0 | 388 / 190 | 695k / 702k | 194 / 197 | 90 / 94 | 36k / 12k | 0.0051 / 0.0062 | 3,543 / 4,352 |
| 8 | u1 | 525 / 300 | 852k / 835k | 183 / 187 | 91 / 95 | 11k / 11k | 0.0041 / 0.0047 | 3,493 / 3,924 |
| 24 | u0 | 187 / 172 | 1.09M / 1.14M | 182 / 185 | 92 / 93 | 20k / 24k | 0.0036 / 0.0035 | 3,918 / 3,982 |
| 24 | u1 | 142 / 135 | 1.35M / 1.12M | 222 / 174 | 101 / 90 | 22k / 39k | 0.0029 / 0.0036 | 3,910 / 4,036 |
| 40 | u0 | 155 / 144 | 1.47M / 1.17M | 212 / 208 | 108 / 100 | 24k / 37k | 0.0028 / 0.0032 | 4,121 / 3,737 |
| 40 | u1 | 140 / 128 | 1.32M / 1.41M | 225 / 231 | 109 / 114 | 34k / 36k | 0.0032 / 0.0030 | 4,226 / 4,240 |
L40 over L8 (mean of the two kinds): steps u0 1.07x, u1 1.23x; deep u0 1.12x, u1 1.20x. Under 1.5x in both: by the engine session's rule,
"circuits are collections, not foundations" stands for G to leg 40 (about 14 hours).
The reach, read in INSTRUCTIONS rather than as a share, is the same at every age: 3,500-4,350 instructions back at L8, 3,700-4,250 at
L40, while circuits grew 1.7-2x and everything behind a skill ('all') grew 1-3x. What matters to a skill lies within a window of about
4,000 instructions behind it, whatever the circuit's length. Timing 24-56 s a save.

## Objection 2 (position is not age), measured 31 Dec ~05:50 UTC (old.js / old.sh, sample hash H on needs.js's 1,024 situations)
For 20 L40 skills per universe (10 from each of the two commonest kinds, 'even' set), each mattering step's function is looked for among
every instruction's value in 200 living circuits of G's L8 save (20 circuits gave identical counts in u0: the population's functions
saturate fast). Skills themselves already computed at L8 are set aside (their steps are old by construction): 7 of 20 in u0, 3 of 20 in u1.
| universe | skills new since L8 | their steps already computed at L8 | their DEEP steps (stair > half the skill's) already at L8 |
|---|---|---|---|
| u0 | 13 | 7.4% | 2.7% |
| u1 | 17 | 7.2% | 4.3% |
Under the engine session's rule (more than a quarter of deep steps already shown at L8 = "near is not young"): NOT met. Near is young:
the deep steps behind a late skill are themselves late. "Collections, not foundations" stands, with objection 2 answered for G.
Limits: 'computed by somebody' means any instruction of 200 sampled circuits, matched on 1,024 situations (a thing and its opposite one).
