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

## Amendment (before any new-host B result was seen)
The container was restarted during A2 (lost at ~21 of 21.7 minutes, rerun) and came back on a different host (kernel
6.18.44-fc-v1252 -> v1300). The rerun A2 ticked 55,202 against 74,556-79,100 for the three runs before. Runs on two machines are
not compared (CLAUDE.md), so A1, B1, B2 (old host) are set aside and reported only, and the set is 3 against 3 on the new host:
A2 (done), A3 (running at this amendment), then B3, B4, A4, B5. The rule is unchanged.
Old host, reported only: A1 29,117,482 (74,935 ticks); B1 31,705,433 (79,100); B2 30,269,069 (74,556).

## Result (new host)
| run | functions added | ticks |
|---|---|---|
| A2 | 21,037,783 | 55,202 |
| A3 | 22,205,253 | 53,842 |
| B3 | 23,343,614 | 57,138 |
| B4 | 23,344,771 | 57,528 |
| A4 | 22,937,116 | 56,164 |
| B5 | 22,948,283 | 57,164 |
Mean B / mean A = 23,212,223 / 22,060,051 = **1.052x** on 1.040x the ticks; finds per tick 405 against 401 (the same world).
**KEEP: lean words stay on by default.** Old host, reported only: B1 and B2 against A1, 1.06x. `TASK_LEAN0=1` restores the old loops.
