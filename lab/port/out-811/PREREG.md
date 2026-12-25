# #811 (measuring session): WHAT KILLS A PHONE UNIVERSE? (asked by the engine session, 08:08 UTC 25 Dec; registered here before any replay, committed at the time of the commit that adds this file)
## (a) the record (done before this registration; `survey2.py`, `survey2.txt`, `survey2-table.txt`, `baserate.py`, `baserate.txt`)
Every slot sample of every chained field log I hold (1,020,547 samples, 49,759 universe-legs). A FALL = a universe that had held 1,000+ creatures under 500 (re-armed over 1,000). 591 falls; 32 of them (25 universes) in logs that carry the
cosmos column. All 32 came during or just after a trial: **but a trial is running in 0.899 of all logged samples**, so "during a trial" is what chance gives. By law: BIRTH_ENERGY_COST 26 of 32, against a base rate of 0.0157 of samples
(about 50x); DEATH_ENERGY_RETURN 2, WORLD_ENERGY_REGEN 2, CHANNEL_TAP_RENT 1, AMP_SOFT 1; **MET_RENT 0**. And an extinction itself undoes the law on probation (#227) and logs it as reverted at the extinction's tick, so F7 u1's
[3420, MET_RENT, 0.2, 0.0689, 0] is the extinction's own entry. MET_RENT is charged only while a universe's metric has moved (`metMoved()?MET_RENT:0`). Limits: 559 falls are in older logs with no cosmos column; recent rigs write
slots once a leg, so an extinction that regrows inside a leg (F7's u1) is invisible to them; the K-drop "reseed" flag in survey2 is not a reseed signal (K runs on through F7's extinction) and is not used.
## (b) replays (registered now)
Saves: #808's horizon leg-20 saves `/home/user/h704-snap/A-L20-{collective,u0,u1}.json` (healthy: 1,610-1,641 alive, 8 inputs). Engine: the shipped `engine.html` (sha1 26be98cb6554). `LAWMUT=0` so no other law moves; the tested law is
set through its own `LAW_DECLARED` row after the population is decoded. A trial carried in the save (#528 saves trials) would never be judged under LAWMUT 0, so it is put back to its `from` value and cleared first (logged as `carriedTrialReverted`; seen in a 20-tick smoke of u0 before any arm ran). 4,000 ticks, SEED 1, `TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20`. Every 100 ticks: alive, births, predation / age / escape deaths, the law's value, `metMoved()`.
Arms per save: C (as saved, LAWMUT 0), M (MET_RENT 0.069, the value F7's trial held), B (BIRTH_ENERGY_COST 1.2, the dearer birth my falls show: trial values 0.94-1.65).
**A world KILLED** = alive under 500 at any sample, or under half its first sample. **A law kills** if its arm is killed in at least 2 of 3 saves and C is not killed on that save.
## (c) decided by (a) and (b) together
- If B kills (2 of 3) and C does not: write the patch the engine session named (a trial judged at once and undone when the living fall under half its baseline), check it byte-identical where no trial falls that far, and replay B's
  worlds under it with the cosmos ON (LAWMUT default) and BIRTH_ENERGY_COST forced to 1.2 at the start of a trial; send the patch and numbers.
- If M kills and B does not: the same, on M.
- If neither kills: trials are not what kills on these saves; say what the killed worlds in (a) had in common, and stop there (no patch).
## (c) registered 25 Dec before any (c) run (after u0 and u1 of (b): B killed on both, C and M not; collective still running)
Patch `out-811/engine-floor.html` = shipped engine.html plus: while a law (or switch) trial runs, if the latest population sample is under `LAW_FLOOR`% (default 50) of the trial's baseline, the trial is judged at once on that count (so it
reverts) instead of waiting out its probation; liveness `cosmos.lawFloor`. Draws nothing. `LAW_FLOOR=0` restores (set as `globalThis.__LAW_FLOOR` in these rigs; the patch file adds the knob to harness-env's KNOBS for shipping).
1. IDENTITY: `lab/port/digest.js`, engine.html against engine-floor.html, cosmos on (LAWMUT default): SEED=3 TICKS=2000 TASKS=1; SEED=11 TICKS=1500 TASKS=1 TASK_N0=8 (the phone world's digest); SEED=1 TICKS=2000 TASKS=1. Pass = equal digests on
   every run whose `cosmos.lawFloor` count is 0 (a run where a trial does fall that far is reported, not counted).
2. THE (b) WORLDS SURVIVE: saves u0 and u1 (and collective if B kills there), cosmos ON, 600 warm-up ticks (any carried trial put back first, so the window fills and gives a baseline), then a BIRTH_ENERGY_COST trial 0.25 -> 1.2 injected
   as the cosmos itself would make one (baseline = lawMean(), viable LAW_VIABLE, probation LAW_PROBATION), then 4,000 ticks. Under engine.html and under engine-floor.html. Pass = under engine-floor every injected world ends with
   at least 1,000 alive and never goes under 500; and the injected trial is undone by the floor (log verdict 0 before its probation ends).
Both pass: send the engine session the patch file and the numbers. Either fails: say which, no ship request.
