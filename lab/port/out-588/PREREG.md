# #588: pay shaped as a tent (`TASK_ZTENT`) on an OLD phone field: registered before the first decision leg

Proposed by the engine session (#678). Today pay grows with a function's grade up to the refusal line (half of a coin flip's grade,
`TASK_ZREFUSE` 50) and is nothing past it. With `TASK_ZTENT` 1 pay peaks at a quarter of noise and falls in a straight line to 1 at a
half; nothing paid today is refused, and pay stays indexed to the running mean. The question: on a field that has had a night to settle
(#586: almost all new functions from 7+ heard words, #587; the deep fraction fell 0.33 -> 0.19), does the pay shape bring DEEP novelty back?

- **Start.** Copies of #586's end state (after #587's leg 21): `/home/user/pbp/profile-pbp`, 3 universes at 8 inputs, about 7.7 hours of
  field age, copied to `/home/user/p588-A/prof` and `/home/user/p588-B/prof`. A 60 s smoke from a third copy (`p588-S`) restored 3 of 3
  with lifetime ticks continuous (44,660 / 118,667 / 45,014 at the end of leg 21 -> 44,719 / 118,711 / 45,075).
- **Arms, run AT ONCE on one host, two cores each, each in its own network namespace on the saved port (8971)** (`lab/port/own-net.py`):
  - A = main `60c3ab43`'s engine (sha1 `21c5c8c58a39`) with `TASK_WPROBE` default 1 (`out-588/x-A.html`, sha1 `70553ca9c1b4`), CPU 0,1;
  - B = the same with `TASK_ZTENT` default 1 too (`out-588/x-B.html`, sha1 `a7eeae42c00a`), CPU 2,3.
  `#long`, DEVMEM=4, JANK=1, three chained legs of 1,320 s (`out-588/fleg.sh <leg>`).
- **Rule, legs 2-3 pooled, per real minute** (equal leg lengths, so per leg; leg 1 is each arm settling after its reload and the change):
  - **PASSES:** zQ B/A at least 1.5, count S B/A at least 0.8, and no universe under 500 creatures at any final read (a dip inside a
    cosmos trial of a dearer birth is read in slot 14 first, #658). The pay shape goes to a decision set.
  - **FAILS:** zQ B/A under 1.1. The pay shape is removed.
  - **Between (1.1 to 1.5), or a guard fails with zQ at least 1.1:** one more pair from fresh copies, cores swapped.
- **Reported:** zQ and S per tick; the 7+ share and the deep rate by word count (predicted to FALL in B); the deep-half share; establishment;
  ticks per leg; alive and inputs held.
- **Analysis:** `node lab/port/out-588/an.js`.
- **Amended at 14:58 UTC, after leg 1 had started and before any #588 sample was read (the rule is unchanged; this is a REPORTED line):**
  the engine session's own pair (#678, from a 126-minute field) found the 7+ share did NOT fall under ZTENT (0.849 -> 0.886) while the
  7+ kind's deep rate rose (0.182 -> 0.315). So the reported prediction here is "7+ share level, its deep rate up", not "7+ share falls".
  And a caution for reading zQ: ZTENT's pay peaks AT a quarter of noise, which is zQ's own line, so functions moved from just above the
  line to just under it would read as a zQ gain. The building ruler (`TASK_BPROBE`), which the pay rule does not read, is OFF in both arms
  here (the run had started); it is to be read in any decision set that follows a pass.
