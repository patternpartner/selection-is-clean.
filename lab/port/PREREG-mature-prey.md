# #514 — predation in a mature field (`REPL_PREY=0`): load-bearing or not? (registered before any B run)

**Why (measured, #509 and this entry):** at eight hours the healthy universes run a predatory ecology (397 thousand prey events per
universe in five minutes) and the depleted ones almost none (906), with sense-verb firings 156 thousand against 103. Migrants reach both
alike (about 50 per five minutes). Whether predation keeps a universe healthy or only comes with health is the question.
**Runs:** B1-B3 (`REPL_PREY=0` on the shipped engine), restarts of #504's field (`mature-run.sh`, 1,300 s). A is #507's three runs of
the shipped engine (13.12 / 13.54 / 13.24 million; mean 13.30). Reported beside the count: total population of the healthy universes
and of the five depleted ones at the end.
- **mean B < 0.95x mean A:** predation is load-bearing at maturity. Next: get it into the depleted universes (a design, not decided here).
- **mean B >= 1.05x mean A AND all three B above mean A:** predation costs a mature field; `REPL_PREY` defaults to 0 (#459 kept it on a
  20-minute verdict; this is the hours horizon), pending one fresh-field check by the measuring session before it ships.
- **otherwise:** level; predation stays as it is and is recorded as neither feeding nor costing a mature field.

## Result
B (`REPL_PREY=0`) 14,014,677 on 75,068 ticks, 11,789,692 on 61,753, 10,965,972 on 56,561 (mean 12,256,780) against A 13.12 / 13.54 /
13.24 million on 64-66 thousand ticks (mean 13,297,673): **0.922x, under 0.95: predation is load-bearing at maturity** by the rule.
Per tick 187 / 191 / 194 against 200 / 210 / 207 (about 0.93x); B's counts spread widely because its tick counts did (56-75 thousand).
The healthy universes held the same population (35.3-36.6 thousand against 36.7-36.9), and the five depleted ones did not regrow either
way (3.2-3.7 thousand without predation against 2.8-3.3 with). So predation adds a few per cent to what a healthy universe finds per
tick; it does not explain the depleted universes, and the rule's "next: get predation into them" is not supported by these numbers.
