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
