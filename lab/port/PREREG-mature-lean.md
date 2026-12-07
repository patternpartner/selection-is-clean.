# #526 - LEAN WORDS AT THE CEILING (byte-identical): mature-field test

**What.** At the 12-input ceiling under kept registers, once no register and no published word holds junk, the junk (`oJ`) and
dependency (`oD`) shadows are no longer kept: every word op (INPUT, NAND, COPY, READ, OUTPUT) touches the word alone, and the epoch
stops zeroing `oD`. Nothing reads them there: junk is made only by an opening, and `oD` is read only at an opening. `TASK_LEAN0=1`
never turns it on (the old loops).
**Identity.** Digests equal to #524's engine (`e9d4aa5a0072`): default SEED 3 2,000 ticks `b1632060`; 12 inputs SEED 1 1,500 ticks
`9e8b4ed7` (lean from tick 50); opening 11 -> 12 SEED 4 3,500 ticks `db04c896` (opened at 1,000 with 6,566 dirty outputs, lean from
1,550); `TASK_KEEPREG=0` `964fd513`; `TASK_NMAX=9` `d871e97e` (lean never on: junk still draining). open-save-test 6/6, pop-test 11/11.
**Node speed:** 12 inputs, 1,500 ticks: 57.2 s against 66.1 s (1.16x).

**Design.** As #524/#525, with the base arm INSIDE the set (#525's lesson): copies of #516's wf2-wfix field, alone, port 8962,
1,300 s, union from its chain. A = the engine with `TASK_LEAN0` default 1; B = the engine as committed. Order A1 B1 B2 A2 A3 B3.
Measure: distinct functions added to the union; ticks.

**Rule.** The world is identical, so this asks only whether the speed carries into a field. **KEEP** (lean on by default) if mean(B)
>= mean(A); otherwise the lean branches are removed (no gain shown is no reason to carry the code). The ratio is reported either way.
