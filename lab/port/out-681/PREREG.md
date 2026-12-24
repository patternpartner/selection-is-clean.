# #681: does a later hour beat an earlier one? (written before any contest ran)
Half the creatures from save X (earlier) and half from save Y (later) of the SAME universe, 850 + 850, in one world for 1,500 ticks (about four
generations). Amplitude, age, store and provision are pooled and dealt at random to both halves. Tags: one on the body (children inherit it), one on the
PROGRAM (children inherit it, and opcode 225, which overwrites a program with a neighbour's, carries it). Nothing in the engine reads either.
- **Ruler**: Y's share of tagged living programs at tick 1,500, as a logit. The body share is reported beside it.
- **Homes**: each contest runs in X's world (ground, record, germline) and in Y's. A creature may only be better AT HOME (its neighbours' words are already
  spent in the other's record), so later wins only if it wins in both.
- **Null**: both halves drawn from X, tags at random, same ticks. Band = the largest |logit| over the nulls, at least three universes, two seeds.
- **Valid** only if all creatures were restored, errs 0, and both tags hold 0.50 at tick 0.
## Rule, per universe (mean logit over two seeds in each home)
- LATER WINS: above the null band in both homes. EARLIER WINS: below minus the band in both. HOME EFFECT: opposite signs, each outside the band. Else EVEN.
- Over a pair of saves: the verdict of at least two of three universes, else MIXED.
## First pair (today): X = f679-B (63 minutes), Y = f680-A (the same field, 126 minutes), same rules
Checks that the instrument sees anything. The night's pairs (legs 2, 5, 8, 11, 14, 17, 20) carry the question.
## The night's question
Consecutive saves (three legs apart) from leg 5 on. **Continuing adaptation**: LATER WINS in at least four of the five pairs. **Adaptation ends**: at
most one of the last three. Else mixed. What each leads to: continuing = the claim gains a measure that a count cannot give, and the next work is what drives
it; ended = novelty runs without adaptation, and the next mechanism must give creatures something that moves (each other), not another pay shape.

## RESULT, first pair (63 against 126 minutes): LATER WINS, 3 of 3 universes, 12 of 12 contests
Later share at 250 ticks 0.75-0.80, at 500 ticks 0.94-0.97, 1.00 by 750-1,000 in both homes. The earlier half had 0-87 births against about 6,000. Nulls 0.37-0.67
at 1,500 ticks (band 0.690 logits). All valid. **The ruler SATURATES**: a wipe-out reads the same whether the edge is small or large.
## AMENDED before any later save was contested (19:15 UTC, leg 5 of the night not yet read)
- The verdict rule stands. Beside it, the EDGE: logit of the later share at tick 500 (this pair: about 3.0). An edge that shrinks pair by pair to the nulls'
  size at 500 is adaptation ending, even while later still wins at 1,500.
- What carries it, exploratory: PART=prog (X's creatures running Y's programs) and PART=body (Y's creatures running X's programs), 750 ticks, one seed each.
- The same field is carried on here (`more.sh`, legs 4 to 6), giving 126 against 147, 168 and 189 minutes.
- **A win here is fitness in this world, not depth or novelty**: births go to the highest recent income (#530), so it says later programs earn more per creature.

## Parts of the first pair (exploratory, one seed each, 750 ticks; nulls at 750: 0.46-0.57)
Later share, collective / u0 / u1: X's creatures running Y's PROGRAMS 0.82, 0.78, 0.98; Y's creatures running X's programs 0.66, 0.09, 0.27; whole later
creatures 1.00. Programs carry most of it, and in two universes a later body is worse with an earlier program: they fit each other.
## Second pair (registered before it ran, 19:22 UTC): another field, a later hour, TODAY'S OLD PAY
X = f677-M (about 126 minutes), Y = f678-A (the same field 63 minutes later, about 189 minutes, `TASK_ZTENT=0` throughout; the contest runs with it 0 too). Same rule,
same edge at 500 ticks. LATER WINS = the first pair was not one field's luck or its youth. EVEN or MIXED = adaptation had already slowed by hour three under the old pay.

## Third pair (registered 19:55 UTC, before its later save exists): the FIRST field again, new pay, X = f680-A (126 minutes), Y = f681-A after leg 6 (189 minutes)
Same rule and edge. Against the first pair (same field, 63 against 126) it asks whether the edge shrinks with age inside ONE field. The nulls are drawn from X as before.
- LATER WINS with an edge at 500 ticks at least half of the first pair's (about 3.0): still adapting at much the same pace at hour three.
- LATER WINS with less than half: slowing. EVEN or worse: ended by hour three on this field.
## Fourth pair, transitivity: X = f679-B (63 minutes), Y = f681-A after leg 6 (189), X's home only, one seed each
Progress is cumulative only if 189 beats 63 at least as fast as 126 did (edge no lower than the first pair's by more than 0.5 logits, 2 of 3 universes). If it loses or is
slower, the later wins are a cycle (each hour beats the last, nothing accumulates), and "still adapting" is not to be read as improving.

## Validity, amended 20:20 UTC (third and fourth pairs not yet read; the second pair's verdict does not depend on it)
"0.50 at tick 0" was checked after one round of births the engine makes at start-up. One contest (p2, u1, Y's home, seed 1) began at 0.52. The halves are equal by
construction at restoration (792 and 792); the 212 births before the first count went 128 to 84 to the later half. So the start may read up to 0.53;
the exact halves are what `boot.restored` counts. The second pair is decided by its other two universes with or without this contest.
## RESULT, second pair (another field, 126 against 189 minutes, old pay): LATER WINS (collective and u0 complete, both homes; u1 finishing)
Later share at 500 ticks 0.90-0.95 (collective), 0.82 (u0), 0.81-0.83 (u1); 0.96-1.00 at 1,500. Nulls at 1,500 0.38-0.65, band 0.637.
**The old-pay world was still adapting at three hours, while its depth was falling** (#677-#678): fitness and depth are separate things here.

## THE EDGE, replaced 20:30 UTC: income per creature-tick, later over earlier (first 250 ticks)
Why: under #530's ranking the later half takes nearly EVERY birth, so the share at 500 ticks (about 0.95) is the fastest a takeover can go. It cannot tell a
small lead from a large one. Income per creature by program tag can. Reading it changes nothing (the share at 250 ticks unchanged in the two repeats made).
Seen before registering: u0 only, X's home, seed 1: 63>126 1.601; 126>189 1.326; 63>189 2.185 (product 2.12); old pay's 126>189 1.108.
Set: every pair of saves, three universes, both homes, two seeds, a null per universe (`earn.sh`, `an-earn.js`). E = geometric mean per universe.
- **ADAPTING**: E above 1.05 and above every null's distance from 1, in 2 of 3 universes. Slowing: read off E per 63 minutes, no threshold claimed on two steps.
- **CUMULATIVE**: E(63>189) at least 0.85 of E(63>126) x E(126>189) in 2 of 3 universes. Under 0.85: partly a cycle. Under E(63>126): a cycle.
- For the night the same: ADAPTING in at least four of the five consecutive pairs = continuing; and leg 5 against leg 20 for CUMULATIVE.

## Next step registered (20:45 UTC): X = after leg 6 (189 minutes), Y = after leg 9 (252 minutes), same field, `earn.sh` (label p5); and 63 against 252 (label p6)
Same two rules (ADAPTING above 1.05 and the nulls in 2 of 3; CUMULATIVE against the product of the steps). Three steps in one field then show whether the gain per
63 minutes settles above 1 or runs to it: steps so far 1.449 and 1.216 (geometric means of three universes).

## RESULT by the earnings edge (20:55 UTC): ADAPTING at hour three, and CUMULATIVE
| | 63>126 | 126>189 | product | 63>189 measured | ratio | nulls |
|---|---|---|---|---|---|---|
| collective | 1.241 | 1.150 | 1.427 | 1.462 | 1.02 | 0.958, 0.963 |
| u0 | 1.633 | 1.335 | 2.180 | 2.190 | 1.00 | 0.993, 1.026 |
| u1 | 1.503 | 1.170 | 1.759 | 1.699 | 0.97 | 0.994, 0.999 |
| geometric mean | 1.449 | 1.216 | 1.762 | 1.759 | 1.00 | |
The gain per 63 minutes fell in all three. Transitive to within 3% in every universe: no cycle. Old pay, other field, 126>189: 1.19, 1.13, 1.13 (last one 1 run of 4 so far).

## A CONFOUND FOUND AFTER THE RESULT (21:00 UTC): longer programs are given more running time
A run may take 8 x its program's length in steps (`TASK_STEPX`), and about 99% of runs use all of it (`capped` against `runs`). Programs lengthen by about one instruction a
half hour and sit at their own cap (0.6-0.9 of creatures). So part of the edge is length. Divided by the length ratio (`len.js`; collective / u0 / u1):
| | earns | length | per unit of running time |
|---|---|---|---|
| 63>126 | 1.24 / 1.63 / 1.50 | 1.14 / 1.11 / 1.13 | 1.09 / 1.47 / 1.33 |
| 126>189 | 1.15 / 1.34 / 1.17 | 1.07 / 1.10 / 1.08 | 1.08 / 1.21 / 1.08 |
| old pay 126>189 | 1.19 / 1.13 / 1.13 | 1.06 / 1.06 / 1.09 | 1.12 / 1.08 / 1.04 |
The adapting verdict survives it (above 1.05 in 3 of 3 under the new pay, 2 of 3 under the old), the size does not. **From here the ruler is earnings per unit of running
time, with the raw figure beside it**, same thresholds; p5, p6 and the night are read that way. A longer program is a real gain for its creature; it is not a cleverer one.

## RESULT, third pair by takeover: LATER WINS, 3 of 3 (36 of 36 contests over three pairs and two fields)
## THE CONTROL FOR ALL OF IT (registered 21:40 UTC, before it ran): X = f679-B (63 minutes), Y = f680-B (the same field after 63 more minutes with every payment sent to a random
living creature), `earn.sh`, label ps; the contest itself pays normally.
If later creatures are better because selection made them so, an hour WITHOUT selection must not improve them: per unit of running time at or below 1.05 in 2 of 3 universes =
the gain is adaptation. Above 1.05 in 2 of 3 = something other than selection (drift in length, the save, the instrument) makes "later" win, and every result above is withdrawn.

## RESULT, the control: ADAPTATION. An hour with random payment left creatures earning 0.0005, 0.005 and 0.001 of what their ancestors earn (needed: at or below 1.05)
Payments per creature 0.007-0.026x, each worth 0.06-0.21x; nulls 0.96-0.99; 12 of 12 runs. Lengths barely moved (0.99, 1.11, 1.07), so length alone buys nothing. Computing ops
fell from 0.72-0.76 of a program to 0.33-0.44. **Selection is not only what improves these creatures, it is what keeps them working**: without it the ability decays within an hour.

## RESULT, the third step (189 against 252 minutes): NOT ADAPTING by the rule. The gain halves every hour
Per unit of running time, collective / u0 / u1 (raw earnings in brackets):
| step | | geometric mean |
|---|---|---|
| 63>126 | 1.085 / 1.473 / 1.325 (1.241 / 1.633 / 1.503) | 1.28 (1.45) |
| 126>189 | 1.080 / 1.209 / 1.082 (1.150 / 1.335 / 1.170) | 1.12 (1.22) |
| 189>252 | 1.022 / 1.084 / 0.976 (1.080 / 1.166 / 1.040) | 1.03 (1.09) |
One universe of three above 1.05 at the last step (two needed). 63>252 measured 1.608 / 2.550 / 1.755 raw against products of 1.541 / 2.542 / 1.829 (0.96-1.04): cumulative, no cycle.
What still rises is program length (1.06-1.08 an hour). New functions did not fall with it (275-312 million a leg, 43-49% deep): **novelty goes on after adaptation has nearly stopped.**
One field; #590's night gives five steps on another.
## Same limit, or three local peaks? (registered 21:58 UTC, before it ran)
The three universes at 252 minutes against EACH OTHER (label x: u0/collective, u1/collective, u0/u1), both homes, two seeds, per unit of running time.
- Some universe beats another by more than 1.10: the losers stopped below a height this same world allows: LOCAL PEAKS. Next: what would let a lineage cross (creatures moving between universes).
- All three pairs within 1.05 of even: a SHARED CEILING, set by the world's rule. Next: a target that moves with the population. Between: unclear, no design follows from it.
First reading (per unit): u1 over collective 1.172, u1 over u0 1.131, u0 over collective 1.033; all eight u1 runs ahead. BUT u1 has run 59,535 ticks, the others 30,935 and 31,742.
**Age check, registered 22:00 UTC before it ran**: u1 as saved at 36,258 ticks (f680-A) against the same two. Still above 1.10 per unit against both: a better lineage, LOCAL PEAKS.
Within 1.05 or below: only older, and then the others have the same way still to go.
Age check result: 1.136 over collective, 1.055 over u0 per unit: UNCLEAR by the rule (lineage and age both). No design follows from it. Read again: "per hour" hides ticks. Raw log gain per
10,000 ticks: u1 0.26, 0.13, 0.04 (to 59,535 ticks); collective 0.24, 0.21, 0.14 and u0 0.55, 0.44, 0.24 (to about 31,000). **u1, the oldest in ticks, has stalled; the other two are
slowing and may have as far to go as u1 has come.**

## A FOURTH STEP CORRECTS THE THIRD (252 to 315 minutes, the same field, today's rules; #683's arm A): the gain did not go on halving
Raw 1.233 / 1.155 / 1.048, per unit 1.164 / 0.970 / 1.013. Geometric means by step: raw 1.45, 1.22, 1.09, **1.14**; per unit 1.28, 1.12, 1.03, **1.05**. By the rule still NOT ADAPTING (one universe of
three), but the collective's largest step per unit in this field is this one. "Halves every hour" and "nearly run out by hour four" were a curve drawn through three points.
What the four steps support: fast for two hours, then a few percent an hour, unevenly, one universe moving while others stand. #591's five steps on another field decide between that and an end.

## #591 (the measuring session): five hourly steps on #590's night. MIXED by the rule, CUMULATIVE by the rule; read here from lab/port/out-591/result.txt
Raw geometric means, saves 66 minutes apart from 44 minutes to 440 (first written here as 63>126 onward, wrong): 1.62, then **1.11, 1.05, 1.13, 1.10, 1.07**. Per unit of running time 1.34, then 1.00, 0.97, 1.05, 1.08, 1.05. Adapting (two of three universes) in three of five late steps, two of
the last three. Leg 5's creatures against leg 20's, met directly: raw 1.45, 1.58, 1.25, against 1.55, 1.61, 1.51 for the product of the steps (0.93, 0.98, 0.83).
So the gain does NOT end by hour seven: 5-13% an hour raw, and gains add up, so it is not a circle. Of the raw 1.42 over five hours only 1.05 is left per unit of running time: **most of the late gain is
longer programs being given more steps**. A longer program is an evolved trait under a drifting cap, so this is adaptation, of one kind mostly. My "nearly over by hour four" (#681) is refuted twice.
