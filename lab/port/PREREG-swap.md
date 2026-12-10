# #601 - AN INPUT IS REPLACED, NOT ADDED (`TASK_SWAP`): does innovation continue at the ceiling?

**The measured facts that predict it.**
- `#510`-`#511`: functions that come into lasting use (ESTABLISHED: paid 50+ times in a later 1,000-tick window) arrive almost only
  right after an input opens; while a world keeps opening, establishment keeps going.
- `#565`'s night (the shipped engine, `204fd727ab56`, measuring session): every universe at 12 inputs by leg 5, and establishment
  (`ev.est`, all 27 universes) is **exactly 0 in every leg from 7 to 16**, through ~2.5 billion payments. The count still rises
  (~70 million a leg). Novelty without innovation.
- The ceiling is the representation: a function is its whole truth table (2^n bits), so each input doubles every word; `#536` (a 13th
  input) cost memory and found less.

**The change.** At the ceiling, when the world's own opening rule fires (unchanged: 30% of a window's payments for functions that
depend on every input), the universe RETIRES its longest-serving variable among inputs 5..11 and a fresh variable takes that slot.
A function's key carries the ids of the swapped variables it depends on, so a function of the new variable is a new function and the
space of variables is unbounded at constant width. Registers and ground cells that depended on the retired variable are cleared, so
nothing is paid for a relabelling. Inputs 0-4 never swap. The swap state is saved with the snapshot. Off (`TASK_SWAP=0`, the default
while untested) is byte-identical: `b892f279` (TASKS), `b4b4f502` (no TASKS), and the 12-input world SEED 11 at 1,500 ticks (`bb43ec7a`, the same on the engine before it). The save round trip: `lab/port/swap-save-test.js`.
A new instrument, `ev.estD`, counts established functions of grade > 8 (`#543`: what establishes at openings is simple, grade <= 8).

**What this is and is not.** It is the world widening itself without the exponential cost, so the supply of simple new stock that
openings gave (`#543`) never runs out. It is not creatures growing more complex. Part of any count gain is mechanical (new variables
make new keys at every depth, as in `#392`); the count is a guard here, not the claim.

**Design (node, already looked at, does not decide):** `lab/port/probe-swap.js`, seeds 11-13, 7,000 ticks, `TASK_N0=12 TASK_NMAX=12`,
swap off and on: establishment per window, swaps, count. Outputs in `lab/port/out-swap/`.
**Design round 1 (a swap allowed every window):** establishment in the last window, off -> on: 63 -> 235, 31 -> 203, 5 -> 289 (deep:
38 -> 101, 21 -> 107, 2 -> 124), so it does what it is for. But the count at 7,000 ticks was 1.07x, 0.46x, 0.43x: it swapped every window
and each swap cleared 2,500-3,000 of ~7,200 registers (at 12 inputs nearly every word depends on every variable). **Round 2:**
`TASK_SWAPW` (ticks at least between swaps), default 4,000; seeds 11-13 to 10,000 ticks, `lab/port/out-swap2/`. The decision arm B
uses whatever SWAPW round 2 supports, fixed here before the first decision run.

**Decision (mature restarts, run by the measuring session on `#565`'s end state, which is at the ceiling with establishment at 0).**
A = the engine at this commit (`TASK_SWAP` 0); B = A with the one literal `__tk('__TASK_SWAP',0)` -> `1`. Copies of the saved field,
alone, 1,300 s, `UNION=bits`, one host, order A1 B1 B2 A2 A3 B3. Void rule as before (host change; A ticks moving more than 15%).
B SHIPS (`TASK_SWAP` 1 under TASKS; `TASK_SWAP=0` restores) if ALL of:
1. **executed**: swaps (`ev.swaps`) happen in at least 20 of 27 universes in every B run;
2. **innovation**: B's establishment added over the run (`ev.est`, summed over universes, last sample minus first), mean over runs,
   is at least 100 AND at least 3x A's mean (A is expected near 0);
3. **count not worse**: mean distinct functions added (field-rate `F`) >= 0.95 x A's;
4. **depth not worse by count**: `ev.z255` summed at the last sample, mean over runs, >= 0.95 x A's;
5. **populations**: universes under 1,000 alive at the last sample, summed over B's runs, <= A's sum + 3.

If (1) fails: the mechanism did not run; the design is wrong, not tested. If (2) fails: removed (swapping does not bring innovation
back). If (2) holds and (3), (4) or (5) fails: not shipped; written up as innovation at a price, and the named next step is a night pair,
because establishment's value is over hours and the restart is 22 minutes. Reported, not gated: `ev.estD` (deep establishment), swaps
per universe, registers and ground cells cleared per swap, ticks.
If shipped: a night on it (measuring session), read for establishment in every leg and `estD` over the night.
