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
