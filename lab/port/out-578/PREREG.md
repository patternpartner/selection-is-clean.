# #578 — THE PHONE GATE FOR TASK_PUB=2 OVER CHAINED LEGS (the phone part of the engine session's #640; registered before the first run)
#639: `TASK_PUB=2` (publish an output only if it is a function new to the universe) passed the mature 12-input set (geo 1.133) and failed
one 20-minute phone gate at 0.925 (bar 0.95), with its per-tick lead still widening. The horizon decides; this is the longer phone gate.

- **State.** Copies of #574's end state (`/home/user/pnight4/profile-pn4`: the phone world `#long`, 3 universes at the 8-input ceiling,
  after a 20-leg emulated night). `/home/user/ph-prof` (the engine session's) is not on this container; this is the mature #long field here.
  It evolved under #625's engine (before #626's steps and allowance); both arms start from the same copy.
- **Arms.** A = main `9f92a13ef99b` (`6560cc37`). B = the same engine with one default changed, `__tk('__TASK_PUB',0)` -> `2`
  (`e83167ad9838`). Both `HASH='#long'`.
- **Emulation.** As #571: `taskset -c 0,1`, `DEVMEM=4`, `JANK=1`, port 8971 (the state's origin), no union chain (F is not read).
- **Legs.** 1,320 s, order A1 B1 B2 A2 A3 B3, each arm chaining its own copy, alone, one host (`lscpu` and kernel logged per leg).
- **Measure.** S within each leg (sum over universes of n - boot at the leg's last sample). Also logged: ticks within the leg (per-minute K),
  paid outputs per VM step (sum of slot `ev.paid` / `ev.steps`), S per tick.
- **Reading (registered by the engine session):** B/A of S in the LAST leg (A3 against B3): **>= 1.00 the phone passes; <= 0.95 fails;
  between, inconclusive.** If a container restart moves the host between A3 and B3, the last leg is read per tick as well, and said so;
  a leg cut by a restart or crash is rerun from the autosave and the cut one kept.

## Result
B/A of S per leg: 1.150, 1.175, **1.057 (A3 against B3) -> THE PHONE PASSES** (registered: >= 1.00). Per tick 1.185, 1.245, 1.037; ticks
0.971, 0.944, 1.019; paid per VM step 1.035, 1.022, 0.978. All six legs on one host (v3140, 2.30 GHz), restored 3 of 3 every leg, `ev.full` 0.
Not a registered guard, but worth reading before shipping: B's `collective` universe ended B2 with 979 creatures and B3 with 760 (A's held
1,702-1,785 in every leg), while still finding about as much as A's (103M and 70M against 70-85M). Written up as #578 in OEE-NOTES.md.
