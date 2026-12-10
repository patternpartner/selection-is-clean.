# #562 — a night on #548's engine (TASK_PAYS 255): the long-horizon check (registered before leg 1)

**Why:** #548 (engine session, shipped from the measuring session's #561 run) raised the payments allowance 128 -> 255 after mature restarts of
#560's end state found 1.52x the count, 1.57x above 255 and 1.52x the summed uncapped grade, mean grade 0.968x. #560 itself sat on its depth
line (0.852x #559's mean grade, threshold 0.85). The night asks whether the gain holds from a fresh start and whether depth falls further.

**Design:** one fresh field alone, default field, pinned engine sha1 `4cf0028cd4b2` (main `78d60440`), same chaining as #553-#560 (22 legs of
1,300 s, `night-leg.sh`, `UNION=bits`, `NAME=ln13 FZ=/home/user/night11`), host kernel 6.18.44-fc-v1478. **#560 ran on v1422**, so ticks per
leg are not comparable; the comparison with #560 is PER TICK. A restart that cuts a leg is rerun from the last autosave and the cut samples
dropped; legs on a third host are reported but left out of the per-tick comparison if their per-tick rate shifts.

**Readings (registered before leg 1):**
- **RATE FALLS** if union new per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once.
- **AGAINST #560, leg for leg, legs 4-22 pooled, per tick, told to the engine session whatever it shows:**
  - **WORSE** if union new functions per tick are under 0.9x #560's, or new functions above grade 255 per tick (new x share above 255) are
    under 0.9x: the night does not carry #548 (revert is the engine session's decision).
  - **DEEPER-COST** if the count holds (>= 0.9x) but the uncapped mean grade of what is new (legs 4-22) falls under 0.85x #560's.
  - Otherwise **CARRIES**.
- Reported, no rule: payments per creature an epoch and gNew/outs per leg (`legs.py`), ticks per leg, opening (first universe at 12; #560
  t = 2,960), depletion, establishment per 1,000 ticks, and the same readings against #559 (two steps back, per tick).
