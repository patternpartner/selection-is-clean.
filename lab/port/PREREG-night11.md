# #560 — a night on #546's engine (TASK_PAYS 128): the long-horizon check (registered before leg 1)

**Why:** #546 (engine session, shipped) raised the payments allowance from 64 to 128 after #559's night showed creatures paid 57-60 an
epoch against 64 from leg 11 on. Mature set: 1.213x the count, 1.192x at grade >= 255, mean grade 0.94x. #559 found 64 payments
shallower than 32 (uncapped grade of new 0.78x) while the count rose 1.43x; #473 found that with no limit the count doubled and size 17+
halved. So the night asks whether the rate holds, whether depth falls further, and whether creatures climb toward 128.

**Design:** one fresh field alone, default field, pinned engine sha1 `67df2d178ddb` (main `c7621f71`), same chaining as #553-#559 (22 legs of
1,300 s, `night-leg.sh`, `UNION=bits`, `NAME=ln12 FZ=/home/user/night10`), host kernel 6.18.44-fc-v1422 (the host of all of #559). A
restart that cuts a leg is rerun from the last autosave and the cut samples dropped; legs on another host are not compared with #559.

**Readings (registered before leg 1):**
- **RATE FALLS** if union new per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once.
- **AGAINST #559 (same host, leg for leg, legs 4-22 pooled), told to the engine session whatever it shows:**
  - **WORSE** if union new functions per leg are under 0.9x #559's, or the count of new functions above grade 255 is under 0.9x: I tell
    the engine session that the night does not carry #546 (their decision whether to revert).
  - **DEEPER-COST** if the count holds (>= 0.9x) but the uncapped mean grade of what is new falls under 0.85x #559's: reported as the
    #473 trade appearing; no rule beyond that.
  - Otherwise **CARRIES**.
- Reported, no rule: payments per creature an epoch per leg (does it climb toward 128), ticks per leg, opening (first universe at 12
  inputs; #559 t = 2,780), depletion (universes under 1,000 at three consecutive leg ends), establishment per 1,000 ticks.
