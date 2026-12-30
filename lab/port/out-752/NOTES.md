# #752 (design, circuits alone in ask-sim.js, 29 Dec 2026): KINDS WITHOUT WALLS
Rule: no regions, one list. A creature learns only from kin: circuits that have its block at G blocks (about 190 instructions each) before the shorter one's end. A newborn's circuit is of the kind that earns most a head among three askers, a skill's grade being shared by all who do it; within a kind the ablest of 200, as today.
- **Take the walls away from a universe that has four kinds** (F27's start, u0, six legs): they stay four, 350 to 580 creatures each, at G 24 and 12, and even when newborns are of a random asker's kind (KT 1). Skills held 71,700-72,100 against 71,000 at leg 5.
- **Start everybody from ONE kind** (region 1's circuits). G 12 and 6: one kind for four legs. G 3: two that stay two (1,087 and 678) on seed 7, one on seed 8. G 2: five by leg 2 and still five at leg 7 (434, 403, 327, 271, 271), effective number 4.6 to 7.3. G 1: sixty small ones. G 2 with random newborns: twenty of uneven sizes.
- **What the universe learns a leg** (different things, legs 6-7): G 2 22,900; four walls from the same single start 20,500; one kind 8,700. Skills a creature gains: 4,500; 5,100-5,500; 9,000. More kinds, more things, each creature less able, as #714 and #716 found.

# The fields (F29 from a grown field, F30 from founders; read 30 Dec, both after leg 5)
| | needs | F29 | F30 |
|---|---|---|---|
| lines with no common ancestor since leg 3, of 2.5% or more | 3 in 5 of 6 | 4 5 5 | 4 3 3 |
| kinds of 2.5% or more (engine's count) | 5 / 3 in 2 of 3 | 5 7 7 | 7 6 9 |
| new kinds of skill gained, B/A | .90 pooled, none under .65 | 0.97 0.98 0.93 | 1.05 0.72 1.02 (pooled 0.94) |
| their mean grade as a share of noise | .90 | 0.99 | 1.01 |
| ticks B/A | .93 | 1.004 | 1.085 |
| circuits' share of a tick, B | 20% | 10-13% | 17-19% |
| page peak of leg 5, B over A, MB | 500 (mean) | +460 | +90 |
| save, gzipped | 1.3x | 1.00-1.08 | 1.09-1.26 |
| fewest alive, reloads | | 1,660, whole | 1,601, whole |
Told beside: skills a creature gains 0.99x and 1.17x (the design had said 0.6-0.9); new kinds of skill needing twelve inputs or fewer 2.0x and 1.27x. In F30 genealogy finds fewer lines than the engine finds kinds because kinds whose circuits are shorter than the longest of leg 3 cannot be read by it, and count as none.

# Line 6 (simulator, 30 Dec): the largest kind cut to 3%; the marked creatures' descendants after legs 1, 2, 3
`inv.sh`, `xK3.html` (marks inherited with the circuit). My first count followed the kind's NAME, which jumped to other kinds when it was small; discarded before the set was run.
| save, seed | cut to | shared | newborns at random | not shared |
|---|---|---|---|---|
| u0-g2-8, 1 | 53 | 234 256 248 | 73 94 72 | 8 0 0 |
| u0-g2-8, 2 | 53 | 237 278 264 | 52 56 72 | |
| u1-g2-8, 1 | 49 | 206 184 171 | 31 36 29 | 2 0 0 |
| u1-g2-8, 2 | 49 | 174 162 180 | 45 36 45 | |
| long-g2-10, 1 | 53 | 194 158 159 | 35 9 11 | 4 0 0 |
| long-g2-10, 2 | 53 | 177 174 162 | 30 37 25 | |
Doubled by leg 3: 6 of 6 shared (needed 4), 0 of 6 random (allowed 1). Kinds of 2.5% or more without sharing: 1-3 after a leg, 1 after two (from 10-13). Line 6 holds.
