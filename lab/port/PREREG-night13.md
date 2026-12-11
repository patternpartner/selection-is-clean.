# #565 — a night on #600's engine (TASK_PAYS 1023 + TASK_NFL 20): the long-horizon check (registered before leg 1)

**Why:** #600 C (engine session, shipped from the measuring session's #564 run) raised the allowance 255 -> 1023 and doubled the payment
table, after mature restarts of #562's end state found 1.21x the count, 1.30x above 255 and 1.27x summed depth, on 0.91x the ticks and
2-3 GB more renderer memory at the peak (9.7-11.0 GB in 1,300 s from a mature state). A night grows the page past that state, so the night
asks three things: does the rate hold, does it carry against #562, and does the page hold memory all night on this 15 GB box.

**Design:** one fresh field alone, default field, pinned engine sha1 `204fd727ab56` (main `c9fd31a3`), same chaining as #553-#562 (22 legs of
1,300 s, `night-leg.sh`, `UNION=bits`, `NAME=ln14 FZ=/home/user/night12`), host kernel 6.18.44-fc-v1478 (the host of all of #562), so the
comparison with #562 is leg for leg. A restart that cuts a leg is rerun from the last autosave and the cut samples dropped; legs on another
host are compared per tick only.

**Readings (registered before leg 1):**
- **RATE FALLS** if union new per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once.
- **AGAINST #562, legs 4-22 pooled, same host:**
  - **WORSE** if union new functions (per leg, summed) are under 0.9x #562's, or new functions above grade 255 under 0.9x: the night does not
    carry #600 (revert is the engine session's decision).
  - **DEEPER-COST** if the count holds but the uncapped mean grade of what is new (legs 4-22) falls under 0.85x #562's.
  - Otherwise **CARRIES**.
- **THE PAGE:** if a leg loses universes (fewer than 27 reporting at its last sample) or the renderer is killed, I report it to the engine
  session at once with the renderer peaks per leg (`memwatch`), whatever the count says; a field that cannot hold a night is a cost the
  restarts could not see.
- Reported, no rule: paid per creature-tick, payments a creature an epoch, gNew/outs and full/outs per leg (`legs.py`), ticks, opening
  (#562 first at 12 t = 2,320), depletion, establishment per 1,000 ticks, renderer peak per leg.
