# #676: what a new function was made from, and publishing only structured words
probe-heard.js (world-identical: 7,361,203 functions with and without it), 8 inputs, SEED 11/12/13, ticks 600-1,200: a new function is deep
(under a quarter of a coin flip's grade for its span)
- 0.87, 0.88, 0.86 of the time when every word heard into its register was deep,
- 0.41, 0.41, 0.37 when none was, 0.18, 0.13, 0.16 when deep and shallow words were mixed.
Only a quarter of live words read are deep (0.26, 0.28, 0.13). Mixing count is confounded with the mix (a mix is two reads or more).

**The arm.** TASK_PUB=3: an output is published only if it was paid AND is deep; everything else is paid and recorded as today, so unlike #670
no income is refused. Control: TASK_PUB=1 (published if paid), the same code path. Base: today's world (PUB 0 at 8 inputs).
The rule reads the same grade as the ruler, so a rise in deep share is partly by construction. What is not: deep functions per CPU-second.
Node design, 2,000 ticks at 8 inputs, SEED 11-13, three arms: deep per CPU-second of PUB3 against BOTH others at least 1.3x on 3 of 3 with count
at least 0.7x and alive within 10%: go to a phone field pair, ruled on deep count AND deep share. Otherwise record and stop.

## NODE RESULT: the registered rule FAILED (needed 1.3x against both on 3 of 3)
Deep per second: PUB3 / today 1.84, 2.32, 2.26; PUB3 / PUB1 1.68, 1.63, 1.08. Count per run / today 1.75, 1.12, 1.11; / PUB1 1.36, 2.64, 0.49.
Seed 13 against the control is what fails. (Seconds are wall time, three jobs on four cores: the script's CPU line printed 0.)
By the rule this experiment stops here.

## A NEW EXPERIMENT, registered before its first run: the phone field, PUB3 against today
Why again: against the SHIPPED world the node reading is 3 of 3 near 2x, the failing comparison is with a control that is not a candidate,
and single node seeds swing severalfold (#397). That is a reason to run it, not evidence that it passes.
A = today, B = TASK_PUB 3 with TASK_PUBN 7 (so it acts at eight inputs only; the opening is untouched). `#long`, chained legs, both at once.
#675 showed one phone pair cannot resolve 20% in totals, so the bar is high. Legs 2-3 pooled, per real minute:
- deep >= 1.5x AND deep share up by at least 0.05 AND count >= 0.8 AND no universe under 500: a decision set of three fresh pairs, then
  one pair against PUB1.
- deep < 1.1x: no, stop.
- between: one more pair with the cores swapped, pooled, the same two lines, then stop either way.

## FIELD RESULT: no; stopped
Legs 2-3 pooled, B/A: count 0.70x, deep 0.79x (line 1.1), establishment 0.08x, ticks 0.77x and 0.67x; deep share 0.301 -> 0.340.
## THE CONFOUND, SETTLED (words-11/12/13.txt): "mixing kinds spoils depth" is FALSE
Every "deep and shallow mixed" function came from a register holding seven or more heard words. Runs of 7+ ALL-shallow words are as shallow
(0.10, 0.13) as mixed ones (0.13-0.18). 1-2 words: all deep 0.85-0.88, all shallow 0.36-0.44. What spoils depth is joining without end.
