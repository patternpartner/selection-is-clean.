# #516 — a constant opening window FROM A FIELD'S START, over hours (`TASK_OPENWFIX` 1 against 0), registered before any leg runs

**Why (measured):** #510: established functions arrive in pulses right after an input opens, and the doubling window (1,000 x
2^(inputs-5) ticks) makes those pulses exponentially rarer. #550 (measuring session): opening SOONER (`TASK_OPENP` 30) gave 1.52x and
1.59x over 151 minutes from a fresh start. #511 tested a constant window only as a 22-minute restart of a mature field (1.016x), which
cannot see an effect build up over hours. #515: width costs about 1.4x per creature-tick from six inputs to ten, so faster opening is
paid for in ticks.

**Design (#550's):** `long-pair.sh`, one leg per harness launch, both fields of a pair running together on this machine. Base = the
shipped engine (sha1 b2147757853b); arm `wfix` = a copy with `__tk('__TASK_OPENWFIX',0)` -> `__tk('__TASK_OPENWFIX',1)`, nothing else.
Default field. Seven legs of 1,300 s per pair (about 151 minutes). Two pairs, `wf1` then `wf2`. If the base engine changes during a pair,
the pair finishes on the engine it began on.
**Measure:** union F at the end of leg 7, R = wfix / base. Beside it: the last leg's ratio R7, size 17+ of what is new, ticks, inputs
held. A count across spaces of different size is partly mechanical (wfix opens more), so the bar to SHIP is set high on purpose.

**What each outcome decides:**
- **SHIP** (`TASK_OPENWFIX` defaults to 1) if R >= 1.15 in BOTH pairs AND R7 >= 1.0 in both.
- **REMOVED** if R < 1.0 in both pairs.
- **Otherwise INCONCLUSIVE, the knob is removed** (the window stays doubling); a disagreement between the pairs is reported as one.
- A pair where either field's reload restored under 25 universes, or that crashed for more than one leg, does not count and is replaced.
