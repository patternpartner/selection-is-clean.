# #571 — the user's phone world (#long) over a night (registered before leg 1)
Requested by the engine session (15 Dec 2026). One `#long` field (3 universes, TASK_NMAX 8) emulated as a Note 8 (`phone-night-leg.sh`:
browser and rig pinned to 2 cores, DEVMEM=4, 412x915, JANK=1), chained 1,300 s legs through a night, reload each leg, engine b8ad1b2f6ce7
pinned, port 8971, UNION=bits. Per leg: whole-browser and largest-renderer memory (memwatch, 5 s), ticks per universe, union new functions,
new per tick, OPEN.n, alive, `seen().ev`, universes restored per reload (popMs, restored).
Decisions (the engine session's, written before the run):
1. Whole-browser memory over 3.5 GB at any point, or rising more than 200 MB an hour over the last three legs -> the phone default needs a
   memory bound (engine session tests a #long SEENMAX/NFL cut).
2. New per tick in the last three legs under 0.7x of legs 2-4, with populations held -> the 8-input ceiling binds the phone world (engine
   session tests #long at TASK_NMAX 10).
3. A reload restoring fewer than 3 of 3 -> a reload bug on the phone path (engine session diagnoses).
4. None of these -> #long stands, recorded as the phone world measured over a night.
"A night" = 20+ legs (about 7.5 hours) unless a container restart ends it; a restart moving hosts is logged per leg (`pn1.host`) and
per-tick figures are compared only within one host.

## Amendment after leg 4 (before any late leg was seen)
- Leg 1 has no final read (SECS 1300 not a multiple of EVERY under JANK=1); legs run 1,320 s from leg 2 on.
- The union F is capped by the rig at ~3M a leg under JANK=1 (one read a leg, RCAP 1M per universe): it is a lower bound and NOT the
  measure for decision 2. Decision 2 reads the world's own count, new to each universe per leg (slot n - boot) per tick of that leg.
- Leg 2's per-tick figure is unusable (leg 1's per-universe ticks were never read), so decision 2's baseline is legs 3-5, not 2-4.
- JANK=1 is kept, so the rig adds no per-minute reads to the page and the memory line stays the world's.
