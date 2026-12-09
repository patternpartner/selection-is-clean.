# #559 — a night on #545's engine (TASK_PAYS 64): the long-horizon check (registered before leg 1)

**Why:** #545 (engine session, shipped) raised the payments a creature may take in an epoch from 32 to 64: mature set 1.44x the count
and 1.42x the count at grade >= 255. #475 showed a payments change can delay OPENING, and #554/#555 that a change can look level in
22 minutes and still shape a night. This is its night.

**Design:** one fresh field alone, default field, pinned engine sha1 `af46763f4797` (main `aa4a59d7`; #545 on top of #538, #528, #530,
#537), same chaining as #553-#558 (22 legs of 1,300 s, `night-leg.sh`, `UNION=bits`, `NAME=ln11 FZ=/home/user/night9`), host kernel
6.18.44-fc-v1422 (the host of #558's legs 16-22). A restart that cuts a leg is rerun from the last autosave and the cut samples dropped
(as #558).

**Readings (registered before leg 1):**
- **RATE FALLS** if union new functions per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once.
- **RATE HOLDS** otherwise. Reported beside it, no rule: ticks and union new per leg against #558 (only legs run on the same host are
  compared; #558's legs 16-22 ran on this host), when the field reaches 12 inputs (#475: payments can delay opening; #558's first universe
  at 12 by t = 2,380), universes under 1,000 at three consecutive leg ends, establishment per 1,000 ticks, the uncapped grade.
