# #553 — a night field on #524's engine (4x payment table, lazy refill): is #552's decline at the ceiling gone? (registered before leg 1)

**Why:** #552 (engine `88818c6bcf48`, before #524) held its rate through a night at the 12-input ceiling but not flat: field new
functions per tick eased about 1% a leg from leg 7 to 18, legs 20-22 at 0.86x legs 4-6. The engine session's #523 found 6.7-8.1% of
a mature field's outputs refused because the 131,072-slot payment table was 90% full, and #524 (shipped) made it 4x bigger with a
lazy refill (1.115x in a mature field). This night asks whether that was the decline.

**Design:** the same arrangement as #552: one fresh field alone, default field, engine pinned (sha1 `e9d4aa5a0072`, repo `7f58de8d`),
22 legs of 1,300 s (`night-leg.sh`, `NAME=ln3 FZ=/home/user/night3`). Read with `analyse-night.js ln3`, `BYIN=1` (input classes) and
`EV=1` (per leg, the share of outputs refused for a full table, from slot column 12).

**Reading (the engine session's rule, registered here before leg 1):**
- **DECLINE REMOVED** if field new per tick in legs 20-22 is at least 0.95x legs 4-6: the decline was the full table, and #524 took it.
- **DECLINE IS SOMETHING ELSE** if it is 0.90x or under: the next question is what falls per universe at 12 inputs (ticks per leg, or
  new per tick), read from `BYIN=1`, with the full-table share beside it to show whether the table is still the cause.
- Between 0.90 and 0.95: reported as partly removed, no claim.
- As before, RATE HOLDS / FALLS against 0.5x; a crash or a boot restoring under 25 universes in two legs running is reported.
**Not a comparison of engines:** #552 and this are single fields; the A/A spread of fields is about 15% (#482), so this reads the
SHAPE of one night (legs 20-22 over legs 4-6), not its level against #552.

## Result (`out-long/ln3.jsonl`; `analyse-night.js ln3`, `BYIN=1`, `EV=1`)
22 legs, 28,560 s of field time (7.9 hours), one field alone on the pinned shipped engine `e9d4aa5a0072` (#524; the engine
session's #525 did not ship, so this is the shipped engine throughout). No crash, no failed boot, 27 universes in every sample.
**Union 444,867,481** (#552, the engine before #518-#524, found 264.9 million in the same field time; one field each, not a comparison).

| Legs | New per tick (field) | Ticks per leg (k) | Per universe at 12, per tick | Full-table share | Paid share | Universes under 1,000 alive |
|---|---|---|---|---|---|---|
| 1-3 | 153, 338, 420 | 90, 74, 62 | -, -, 459 | 0.0000-0.0003 | 0.50-0.53 | 0 |
| 4-6 | 424, 419, 423 | 54, 54, 52 | 501, 498, 493 | 0.0000-0.0004 | 0.50-0.53 | 0 |
| 7-12 | 411, 411, 393, 394, 400, 405 | 47-51 | 470-495 | 0.0001-0.0006 | 0.43-0.49 | 1 |
| 13-19 | 415, 419, 411, 410, 414, 407, 412 | 47-53 | 489-510 | 0.0002-0.0009 | 0.42-0.44 | 1-2 |
| 20-22 | 391, 361, 388 | 44-46 | 469, 445, 476 | 0.0003-0.0005 | 0.42-0.43 | 2-3 |

All 27 universes at 12 inputs from leg 4 (first at 35 minutes).
**Legs 20-22: 379.8 new a tick against 422.0 in legs 4-6 = 0.9001x. By the registered rule (between 0.90 and 0.95): PARTLY
REMOVED, NO CLAIM** - and it sits on the lower line, so read it as such.
**What the night shows beside the rule:**
- **#524 removed the full-table refusals** (under 0.1% of outputs at every leg, where the engine session measured 6.7-8.1% on the old
  table in a mature field), and **the middle of the night is flatter than #552's**: legs 8-19 at 0.966x of legs 4-6 (#552: easing
  about 1% a leg from leg 7 to 18). So the table was part of #552's decline.
- **The last three legs fell anyway** (412 in leg 19, then 391, 361, 388), with no full-table refusals, so that drop is not the table.
  It is in finds per tick per universe (493 -> 445-476), not only ticks. Depleted universes grew through the night (none until leg 8,
  three of 27 by leg 22, down to 352-504 creatures): #509's late-field depletion, which #514 found is not predation. Whether the
  late drop is those universes or a field-wide trend is not separated by one field.
- The share of outputs paid fell 0.53 -> 0.43 by leg 10 and then held; it does not track the late drop.
- Memory: peaks 5.8-8.5 GB, no trend after leg 4.
