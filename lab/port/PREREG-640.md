# #640 — TASK_PUB 2 as the default: a new experiment after #639 (registered before any of its runs)
#639's rule failed on one 20-minute phone gate (0.925; per tick 1.43x on 0.63x the ticks, the per-tick lead still widening) after passing the
mature 12-input set (geo 1.133). #639's runs designed this rule and do not decide it; every run below is new.
**Parts (each alone, one host per part, `UNION=bits`):**
1. **Phone over chained legs (measuring session, #578).** A mature `#long` field (copies of `/home/user/ph-prof` or the measuring session's
   phone-night end state), A = main (`9f92a13ef99b`), B = the same engine with `TASK_PUB` defaulting to 2; legs of 1,320 s, A1 B1 B2 A2 A3 B3,
   2 cores, DEVMEM=4. Reading on the LAST leg's S: >= 1.00 passes, <= 0.95 fails, between inconclusive.
2. **Mature 12-input (engine session).** Two new pairs from copies of `/home/user/sw601/prof`, 1,200 s, order A B B A, `#arms=TASK_PUB:2`.
   S from the 600 s sample to the last. Passes if both pairs > 1.00 and their geometric mean >= 1.05, and z255 geo >= 0.90.
3. **Fresh default fields (engine session).** Two new pairs (bare link against `#arms=TASK_PUB:2`), 1,080 s. Passes if both B/A on S >= 1.20.
**Decision.** All three pass: SHIP `TASK_PUB` 2 everywhere. Parts 2 and 3 pass and part 1 fails: SHIP `TASK_PUB` 2 only where `TASK_NMAX` > 8
(the phone world keeps 0; `#long` is the only shipped field with the 8-input ceiling); that default is checked byte-identical on the 8-input
digest (`1cd4ca31`) before it ships. Part 2 or 3 fails: NOT SHIP. Part 1 inconclusive with 2 and 3 passing: the desktop-only branch.
