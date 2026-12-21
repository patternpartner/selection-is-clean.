# #644 — a population held under the array (`TASK_POPMAX` 1,200): decision set (registered before any of its runs)
Design (lab/port/out-644, which designed this rule and does not decide it): since the payment lifts, universes fill ~1,700 of 1,800 slots
in every regime and K=100's price no longer holds them (#416 shipped it holding about half). Held at 900, a mature 12-input field found
1.074x (1.57x the ticks, about 1.27x per creature-tick); on the phone 0.856x in all but 1.448x in the last 10 minutes, and at 1,200 0.931x
in all and 1.439x late, with outputs per run 42-62 against 30-34 (ranked births contest scarcer slots). The early deficit is a mature
field falling to the cap, births stopped until it does. Engine: main (`e786a419cacb` + the off knob, sha recorded per run). B = the same
engine with `TASK_POPMAX` 1,200. Every run new, alone, one host, `UNION=bits`, 1,200 s unless said.
**Parts:**
1. **Mature 12-input.** Two pairs from copies of `/home/user/sw601/prof`, `#arms=TASK_POPMAX:1200`, order A B B A.
   Primary: S over the last 10 minutes (sample 600 s to the end). Passes if both pairs > 1.00, geo >= 1.04, and z255 (whole run) geo >= 0.95.
2. **Phone `#long`.** Two pairs from copies of `/home/user/ph-prof`, 2 cores, DEVMEM=4, B = engine copy defaulting to 1,200, order B A A B.
   Primary: S over the last 10 minutes. Passes if geo >= 1.15 and both > 1.00, with whole-run S geo >= 0.90 and z255 geo >= 0.95.
3. **Fresh default fields.** Two pairs (bare link against `#arms=TASK_POPMAX:1200`), 1,080 s, order A B B A. A guard: passes if whole-run S
   geo >= 0.95 and z255 geo >= 0.90, and B's universes at 7+ inputs at the end, summed over pairs, are at least half of A's (#475, #628).
**Reported, not gates:** establishment (`ev.est`, `estD`) per arm (#643's promise: since #640 it is near zero in both arms of every regime,
so it cannot resolve a 1.1x effect here); ticks, mean creatures, outputs per run.
**Decision.** All three pass: SHIP `TASK_POPMAX` 1,200 under TASKS (`TASK_POPMAX=0` restores), new digests recorded, message the measuring
session. Parts 1 and 2 pass, 3 fails: NOT SHIP (a fresh field is the first thing a viewer sees), and the next design is a cap that grows
from the founders' size. 1 or 2 fails: NOT SHIP, knob removed, recorded as #644's null.

## Result: NOT SHIP (part 2 failed on its first pair; the remaining runs could not change the decision and were not run)
- Part 1, mature 12-input: late 1.116 / 1.219 (geo **1.166**), whole 1.208 / 1.101, z255 1.374 / 1.230 (geo 1.300), ticks 1.19 / 1.16,
  creatures 1,199 against ~1,678. PASS. Quiet: the three shipped runs (design and set) read 99.2, 102.2 and 99.7M in the last 10 minutes;
  the two 1,200 runs 114.1 and 121.5M.
- Part 2, phone: pair 1 late **0.820**, whole 0.763, z255 0.390. Part 2 needs both pairs > 1.00: FAIL. The phone is too noisy for two pairs
  to resolve this: two runs of the SHIPPED engine from the same saved state (design p-a, set s-p-a1) read 198M and 134M (1.48x), and the
  design's "outputs per run rose to 42-62 under the cap" did not reproduce (36-37 in s-p-b1). The design's phone 1.44 and the set's 0.82
  are both inside that spread. Run s-p-a2 was stopped two minutes in (files kept as `out-644/stopped-*`); part 3 was not run.
- Establishment: phone 74 against 93; mature 0 in every run.
The mature result is a new experiment's design, not this one's verdict: `PREREG-645.md`.
