# #579 — #578's chains extended (asked by the engine session): is B's collective universe collapsing? (registered before A4)
Same states (#578's two chains, continued: /home/user/ph578/A/prof and /B/prof), same engines (A `9f92a13ef99b`, B `e83167ad9838`,
`TASK_PUB` 2), same emulation (2 cores, DEVMEM=4, JANK=1, port 8971, `#long`), same host if it holds, legs of 1,320 s, order A4 B4 B5 A5 A6 B6.
New: `HIST=1` (field-rate.js, read-only) records every universe's history rows at each leg's end: alive and births every ~250 ticks, kept
by the shell across reloads. Also logged per leg: each universe's alive at the last read and its cosmos law trial (slot law block).

- **Collapse line (the engine session's):** any B universe under 500 creatures at any history row or read, or with no births across a whole
  leg. **If B crosses it and no A universe does: the engine session reverts or does not ship TASK_PUB 2.** If B's collective stays above 500
  and finds within 0.8x of A's collective in the last leg (B6 against A6): the ship stands. Otherwise reported as it falls.
- Also per leg: B/A on S, ticks, paid per step, as in #578.
- **Known before the run** (from #578's saves, read for diagnosis): B's collective holds a law trial raising `BIRTH_ENERGY_COST` 0.25 ->
  0.549, overdue (probation remaining -532 at B3's end); its births fell to 0 in the last history interval of B3 and alive to 760. Whether
  the trial is judged and reverted during B4 is part of what this run shows. The line above is unchanged by it.
- Engine session told at B4's end if B's collective is under 700.

## Result
Collapse line: **not crossed** in either arm (B's lowest history row 745, in B4; every universe had births in every leg). B's collective stayed
above 500 and in the last leg found **1.217x** A's collective (>= 0.8): **the ship stands.** Whole-field B/A on S: 1.203, 1.259, 1.272 (per tick
1.035, 1.167, 1.247). B's collective's birth-cost trial (0.25 -> 0.549) was judged and reverted during B4; it regrew to 1,721 by B4's read.
Establishment (#643's request, reported): A 334, 244, 213 a leg (nearly all in u1, nearly all deep); B 446 (a burst in the regrowing
collective), 4, 21. Written up as #579 in OEE-NOTES.md.
