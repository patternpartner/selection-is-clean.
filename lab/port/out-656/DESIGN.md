# #656 design (node, long as node allows): is the late drift to coin flips a VALUE problem?

Evidence: #583 (measuring session, fresh `#long` on da9adee, PUB 0): structured new functions per leg 125.4M, 34.6M, 10.7M; mean
uncapped grade 0.44, 0.76, 0.86 of noise. So #652's 13x was a first-leg transient: at the 8-input ceiling the world drifts to
coin-flip tables under either PUB. #581 (PUB 2): 0.86-0.90 of noise in every leg 2-20 while its count per minute doubled.
Hypothesis (corrected by the measuring session: a coin-flip table grades 234 at 8 inputs, 951 is ten): at 8 inputs pay is the grade
and the 255 ceiling sits ABOVE noise, so pay is largest for a coin flip; the world is paid most for noise and drifts to it once the
shallow structured stock is spent. At 10+ inputs the ceiling sits below noise and pay cannot tell the two apart. A value rule either way.

Knob: TASK_ZREFUSE = p. Past five inputs a function graded at or above p% of ZNOISE[m] is refused pay (as a trivial word is):
no pool, no count, no ground write. 0 = off (byte-identical; checked at the end of #655's set).
Arms (TASK_NMAX 8, PUB 0 default): base; ZREFUSE 50 (the zLo line); ZREFUSE 25 (the zQ line). Seeds 11-13. As many ticks as fit
in one launch, EVERY 1,000, reading zLo and zN per window: the decay must appear in the base arm, or node cannot answer this.
Rulers: zLo and zQ per window (absolute counts; under ZREFUSE 50 every paid new function is zLo by construction, so zQ, a
quarter of noise, is the ruler it does not select on directly), count beside.
- Base shows the decay (late-window structured share < 0.5x the early) AND ZREFUSE 50 keeps late zQ >= 1.5x base on 3 of 3:
  register a phone night pair for the measuring session (the horizon where the decay was seen), zQ and zLo per leg.
- Base shows no decay in node: node cannot test it; send the pair to the measuring session as a design night instead.
- ZREFUSE kills worlds or cuts zQ: the value rule is not the lever; record it.

## RESULT (node, phone world, 10,000 ticks; per 1,000-tick window: new functions / structured (zLo) / deep (zQ))

- Base decays on 3 of 3: structured share per window peaks at 0.6-0.8 (2-4k) and ends at 0.06, 0.12, 0.04; structured per window falls
  from 9.8-16.7M to 0.9-1.6M. This is #583's field decay, in node.
- TASK_ZREFUSE 50 holds on 3 of 3: structured per window 14-26M to the end, still level or rising at 10k; count level (0.90, 1.04,
  0.91x); alive level. zQ (quarter of noise, which the rule does not select on directly) in the last three windows: s12 19.3M against
  2.8M (6.9x), s13 20.1M against 0.3M (67x); s11 lacked per-window zQ (run before the column), total 42.8M against 10.0M (4.3x).
- TASK_ZREFUSE 25 (s11) starves the world: 6.1M new functions against 142.5M.
By the table: register a phone night pair (measuring session) and run a chained design pair here first.
