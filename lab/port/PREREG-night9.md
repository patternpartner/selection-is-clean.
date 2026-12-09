# #558 — a night on #538's engine (the similarity/amplitude-predation scan skipped under TASKS): the long-horizon check (registered before leg 1)

**Why:** #538 (engine session, shipped) skips applyEntropy's scan under TASKS: 1.16x the count in mature restarts, all from ticks
(1.148x), per tick level. The scan also carried amplitude predation, so removing it changes the ecology, and #554/#555 showed that a
change can look level in 22 minutes and still shape a night (collapses, slowing while full). This is its night.

**Design:** one fresh field alone, default field, pinned engine sha1 `03513796c8f1` (main `3cb75fb0`, #538; includes #528, #530, #537),
same chaining as #553-#557 (22 legs of 1,300 s, `night-leg.sh`, `UNION=bits`, `NAME=ln10 FZ=/home/user/night8`), host kernel
6.18.44-fc-v1362 (the host #556-#557 ran on).

**Readings (registered before leg 1):**
- **RATE FALLS** if union new functions per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once (the scan's
  removal would then cost the long horizon what it bought in 22 minutes).
- **RATE HOLDS** otherwise. Reported beside it, no rule: ticks per leg and union per leg against #557 (same host and chaining, one
  field each), universes under 1,000 at three consecutive leg ends (as #555), establishment per 1,000 ticks, the uncapped grade.
