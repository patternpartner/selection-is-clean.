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

## Pair wf1 (counts: every reload legs 2-7 restored 27 of 27 in both fields)
| leg | base F | wfix F | cumulative R | leg R | leg ticks wfix/base |
|---|---|---|---|---|---|
| 1 | 4,766,376 | 4,855,031 | 1.02 | 1.02 | 0.95 |
| 2 | 11,284,587 | 13,354,869 | 1.18 | 1.31 | 0.81 |
| 3 | 18,647,263 | 22,075,981 | 1.18 | 1.18 | 0.88 |
| 4 | 25,534,300 | 31,047,113 | 1.22 | 1.30 | 0.78 |
| 5 | 31,875,670 | 39,208,109 | 1.23 | 1.29 | 0.57 |
| 6 | 38,615,566 | 46,968,997 | 1.22 | 1.15 | 0.45 |
| 7 | 44,219,966 | 53,620,680 | **1.213** | **1.19** | 0.30 |
Inputs held at the end: base 1 at 7, 26 at 8; wfix 2 at 10, 14 at 11, 11 at 12 (the ceiling). Ticks in all 0.74x. Size 17+ of what is
new over the run about level (278,589 against 274,255 at the end sample). wf1 clears R >= 1.15 and R7 >= 1.0; the rule needs wf2 too.

## Pair wf2 (counts: every reload legs 2-7 restored 27 of 27 in both fields)
Union at leg ends, base / wfix: 4.30 / 4.44, 9.22 / 11.47, 16.17 / 19.00, 23.21 / 28.55, 29.96 / 37.45, 35.79 / 44.52, **41.03 / 50.66
million: R 1.235, last leg R7 1.17**, ticks 0.79x in all. Inputs held at the end: base 27 at 8; wfix 4 at 10, 8 at 11, 15 at 12.

## Ruling: SHIP
Both pairs: R 1.213 and 1.235 (>= 1.15), R7 1.19 and 1.17 (>= 1.0). `TASK_OPENWFIX` defaults to 1 (engine sha1 `c1ec4907766b`);
`TASK_OPENWFIX=0` restores the doubling window (digest at 2,000 ticks `4fe346ea`, unchanged). Rigs: substrate-test 264/0 at 40, default and
900; open-save-test 6/6; pop-test 11/11.
**Caveats that travel with it:** a count across spaces of different size is partly mechanical (the arm's universes hold 10-12 inputs
against 8); the 12-input ceiling now binds (15 of 27 universes at 12 by 151 minutes in wf2), so past about 2.5 hours the gain should
shrink unless the ceiling is raised; size 17+ of what is new about level at the end samples.
