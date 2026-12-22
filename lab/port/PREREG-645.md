# #645 — the 1,200 cap where the world is wide (`TASK_NMAX` > 8 only): registered before any of its runs
#644 (NOT SHIP) found the cap ahead in a mature 12-input field (late geo 1.166, z255 1.300, against a quiet base: three shipped runs within
3%) and could not resolve the phone (two shipped runs 1.48x apart; its pair read 0.82). That set designed this rule and does not decide it;
every run below is new. The proposal: `TASK_POPMAX` defaults to 1,200 where `TASK_NMAX` > 8 (the desktop and default fields), 0 where it is 8
(`#long`, the phone world, unchanged and byte-identical on the 8-input digest `6ab6fff9`). Engine main (sha per run); B = `#arms=TASK_POPMAX:1200`.
**Parts (each run alone, one host, `UNION=bits`):**
1. **Mature 12-input.** Two new pairs from copies of `/home/user/sw601/prof`, 1,200 s, order B A A B. S over the last 10 minutes (sample 600 s
   to the end): passes if both pairs > 1.00, geo >= 1.04, and z255 (whole run) geo >= 0.95.
2. **Fresh default fields.** Two pairs (bare link against `#arms=TASK_POPMAX:1200`), 1,080 s, order A B B A. Passes if whole-run S geo >= 0.95,
   z255 geo >= 0.90, and B's universes at 7+ inputs at the end, summed, at least half of A's.
**Reported:** ticks, creatures, establishment, outputs per run.
**Decision.** Both pass: SHIP the cap where `TASK_NMAX` > 8 (`TASK_POPMAX=0` restores), 8-input digest checked unchanged, measuring session told,
and a phone verdict left to a design that resolves its noise (chained legs). Either fails: NOT SHIP, the knob stays off for a phone design only.

## Result: NOT SHIP (part 1 failed on its first pair; the rest could not change it and was not run)
- Part 2, fresh, pair 1: whole 0.874, late 0.795, z255 0/0 (no new function reached 255 in either arm of an 18-minute fresh field: the guard
  reads n/a), 7+ inputs 0/0. Pair 2 was stopped a minute in (`out-644/stopped-t-f-b2.*`).
- Part 1, mature, pair 1: late **0.956**, whole 1.039, z255 1.174, ticks 1.26. Needs both pairs > 1.00: FAIL.
- Pooled over every mature run of #644 and #645 (not a decision): last 10 minutes, shipped 99.2, 102.2, 99.7, 104.1M (mean 101.3, SD 2.3%),
  capped at 1,200 114.1, 121.5, 99.5M (mean 111.7, 1.10x, SD 10%). No universe collapsed in any capped run (minimum 1,195 creatures).
