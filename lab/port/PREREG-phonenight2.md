# #572 — the phone world (#long) through a night on #622's engine (registered before leg 1)
Requested by the engine session (16 Dec 2026). Same rig as #571 (`phone-night-leg.sh`: 2 cores, DEVMEM=4, 412x915, JANK=1, port 8971,
UNION=bits, 1,320 s legs, reload each leg), NAME=pn2, engine `70555ae8b20a` (main b859a16b: TASK_STEPX 4, TASK_RBFULL 1) pinned in
/home/user/pnight2, 20 legs. Measure: n - boot per tick of each leg, summed over the 3 universes (as #571's amendment), ev.full, memory,
restored per reload, ticks per leg and per minute, lscpu per leg.
Decisions (the engine session's, registered before #622 shipped):
- Legs 18-20 n-boot per tick >= 1.1x #571's 7,065 (i.e. >= 7,772) with ev.full near 0 -> the phone ceiling was the table; C stands on the phone.
- Under 0.9x (< 6,359) -> RBFULL costs a #long night; the engine session gates RBFULL off for TASK_NMAX<=8.
- Between -> no change.
- #571's memory and reload lines are re-read as guards (3.5 GB; 3 of 3 restored).
Reported beside the per-tick figure: new per real hour (n-boot per leg), since STEPX 4 makes a tick dearer.
**Host:** #571 ran on v1782 (Xeon 2.10 GHz); this starts on v2641 (Xeon 2.30 GHz). The engine session asked that a host mismatch be treated
as unresolved. So a decision drawn from this night against #571 is provisional unless the engine session accepts the per-tick comparison
across hosts, or a same-host #571-engine control is run.
