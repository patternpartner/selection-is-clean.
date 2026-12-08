# #556 — a night on #530's engine (births ranked by recent income, REPL_RANK 1): does the rate per tick still fall by legs 20-22? (registered before leg 1)

**Why:** #530 (engine session, shipped) gives free birth slots to the highest recent earners instead of array order; in mature
restarts it found 1.016x the count with what is new nearly twice the size (mean 216-222 against 116-118). It was judged over 22 minutes
of a mature field. #554 (before #528) slowed to 0.44x while full; #555 (#528) held at 1.05x. This night asks whether a whole night on
the shipped engine (#528 + #530) holds, as the engine session asked.

**Design:** one fresh field alone, default field, pinned engine sha1 `f0102ce4cbf2` (main `17cf4be4`, #530; includes #528), same
chaining as #553-#555 (22 legs of 1,300 s, `night-leg.sh`, `NAME=ln8 FZ=/home/user/night6`), host kernel 6.18.44-fc-v1362 (the host
#555's last three legs ran on). Read with `analyse-night.js ln8`, `analyse-law.js ln8`, and the copy-share bins (field-rate column 15).

**Readings (registered before leg 1):**
- **RATE FALLS** if field new functions per tick in legs 20-22 are under 0.5x legs 4-6: I tell the engine session at once (a ranked
  world that slows over hours is a long-horizon cost #530's 22-minute test could not see).
- **RATE HOLDS** if at least 0.5x. Reported beside it, no rule: the ratio against #555's 1.05x (one field each), the healthy universes'
  own finds per tick (leg 4 against leg 22), the mean formula size of what is new per leg against #555's (a count across one
  12-input space is comparable; the grade is an upper bound), the output mix, and depleted universes (as #555: none under 1,000 at
  three consecutive leg ends).
