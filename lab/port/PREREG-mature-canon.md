# PREREG #517 — a cheaper wide tick in a mature field (`oCanon` and the ground read by set bits)

**Change.** `oCanon` (a word's canonical truth table, before every judgement) and the ground read (a READ that misses its neighbours)
permuted a word of 2^n bits one bit at a time through the epoch's random row map. Both now visit only the set bits (the ground read
through an inverse map, `oRowI`, valid only at the width it was drawn at). Byte-identical: digests equal on a world started at 12 inputs
(`241a19e0`), at 10 (`3932e8fc`), a world that opens 11 -> 12 mid-run (`736f18d6`), and the default world (`80060195`). In node a world
held at 12 inputs runs 1.51x the ticks per second, at 10 inputs 1.2x, and the default world (5-6 inputs) is unchanged.

**Why a field run.** A phase profile of #516's field at 151 minutes on its own origin (`out-phase/wide516.json`) put `oCanon` at 28% of
a 12-input universe's loop and the task ops at 68%. #395b found a 16% node speed-up that bought a field no ticks. This asks whether the
mature field turns the cheaper tick into functions.

**Design.** `mature-run.sh`'s design on a copy of #516's wf2-wfix field (151 minutes, universes at 10-12 inputs, port 8962), alone on the
machine, 1,300 s each, union carried from the field's chain. Four runs, interleaved: base, new, new, base. Engines frozen as copies.
Measure: distinct functions added to the union in the run (F_end - F_start), and the field's ticks.

**Decision.** The change stays whatever this shows (it does not change the world). What it decides is the next step:
- new/base >= 1.10 on functions in both pairs: the wide tick's cost is the field's binding constraint; continue with the next costs on the
  wide path (the task word loops, `oSz`, `oKeepRegs`).
- below 1.10 in either pair: record that node speed again did not carry to the field and stop speed work on the wide path.
Run-to-run SD of this design is 2.4-4% (#505-#507), so 1.10 is outside two runs' noise.

## Result (all four runs, alone, 1,300 s, engines base c1ec4907766b and new 88818c6bcf48)
| run | functions added | field ticks |
|---|---|---|
| b1 | 11,691,586 | 32,518 |
| n1 | 15,646,398 | 43,460 |
| n2 | 15,516,859 | 43,475 |
| b2 | 11,117,894 | 31,212 |
Pair 1 (b1, n1) 1.338x; pair 2 (n2, b2) 1.396x; ticks 1.336x and 1.393x. **Both >= 1.10: the wide tick's cost binds; continue on the
wide path.** The node speed-up (1.51x at 12 inputs) carries to the mature field almost one for one, unlike #395b's.

## #518 addendum (registered before its runs): the canonical store
Registers held in canonical row order while the row map is valid (see the engine comment above `oPermRegs`). Byte-identical digests
on a 12-input world, a world opening 11 -> 12, the default world and a `TASK_KEEPREG=0` world (`d7328ba2`). Node: 800 ticks at 12
inputs in 36 s against 51 s (#517) and 86 s (before #517). Field check, the same design, ONE pair (new then base, base = #517's engine
88818c6bcf48): the change stays whatever it shows (byte-identical); >= 1.10x functions continues the wide-path work (the next cost
from a fresh profile), below 1.10 stops it.
**#518 result:** n1 22,035,819 functions on 62,379 ticks (every universe at 12 inputs by the end); b1 (#517's engine) 16,453,034 on
45,704. **1.339x the functions, 1.365x the ticks: >= 1.10, continue.** Against the engine before #517 (b1/b2 above, 11.1-11.7M) the
same mature field now finds about 1.9x in 1,300 s.
