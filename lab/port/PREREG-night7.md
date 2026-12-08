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

## Result (`out-long/ln8.jsonl`, deduplicated by `dedupe-legs.js` into `ln8c.jsonl`; `analyse-night.js`, `analyse-law.js`)
22 legs, 7.9 hours of field time, one field alone, pinned `f0102ce4cbf2` (#530), host kernel v1362 throughout; 27 universes in every
sample. **Instrument faults, in order** (`/home/user/night6/LEG12-OOM.txt`): leg 12 was cut twice by the cgroup OOM-killing the
renderer (8.5 GB beside the rig's 4 GB key table), fixed by holding the union as a 512 MB bitmap (`UNION=bits`, exact); a 1.5-hour
pause between legs 12 and 13 (the session idle, then a container restart); and at the end of leg 19 **the chain write hit node's 2 GB
single-write limit at 544.5 million keys, left a truncated `.bin`, and the next leg loaded a fraction of the union** (544 -> 110
million), after which the union counted re-finds as new. `field-rate.js` now writes the bitmap itself as the chain and refuses a
`.bin` that does not match its count.

**So the registered measure (field-union new functions per tick, legs 20-22 against 4-6) cannot be computed.** It is valid through
leg 19's first run: 813 a tick in legs 4-6, then 821-874 (legs 7-11), 916-1,110 (legs 13-18), **1,141 in leg 19 (1.40x)**, union
544,463,839 at 6.85 hours. **Substitute, stated as such: each universe's own new functions per tick** (slot [3] over slot [1], within a
leg, untouched by the chain): **798 in legs 4-6, 946 in legs 20-22, 1.186x: RATE HOLDS** (bar 0.5x). Per leg: 735, 826, 846 (legs
4-6), 839-931 (7-19), 943, 955, 942 (20-22).
- **Per tick up, per hour down until the rig fix:** ticks per leg fell 45,861 (leg 4) -> 26,653 (leg 17), then rose to 28-34 thousand
  after the bitmap (less memory pressure), so finds per real hour fell less than ticks; the night is judged per tick.
- **No universe ever under 1,000** (lowest sample 1,410). **Four universes ended at a birth cost of 0.010 (25x cheaper than 0.25), and
  their verdict logs show it was JUDGED AND KEPT** (e.g. u5: BIRTH_ENERGY_COST 0.25 -> 0.01, kept, at tick 970). Under #528 an unjudged law
  reverts on reload, so these are the cosmos's own decisions, not frozen trials. They stayed healthy.
- **Output mix:** copies 0.43 in leg 1 falling to 0.21-0.24 from leg 7, paid 0.33 rising to 0.48 then 0.38-0.41 late. Under ranked births
  the copy share starts high and falls, where #553-#555 started low and rose to the same level.
- **Depth:** the grade is pinned at its ceiling (p50 = p90 = 255 from leg 5), so this engine cannot show depth past 255; the uncapped
  ruler (`ev.zSum/zN`, main c52bacdb) is for the next night.
**Beside #555** (#528 alone, same chaining, partly the same host): legs 4-6 union per tick 813 against 424, union at 6.85 hours 544.5
against 452.8 million. One field each; ranked births roughly doubled the per-tick rate from a fresh start, and neither field slowed.
