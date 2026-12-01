# #499 — first-payment opening in a MATURE field (design, written before any run)

**Why:** #476's rule (only a creature's first payment of an epoch counts toward opening) restored opening in fresh fields and bought
no count at 20 minutes. #493 held 17 of 27 universes at six inputs for two hours, and #438's long pairs (most universes at seven
inputs or more) gained 1.27-1.42x at 150 minutes. The question is whether opening pays where a field has matured.

**Design (`mature-run.sh`):** every run starts from the same saved state, #493's field at 132 minutes, and runs alone for 20 minutes.
Runs in order: A1 (shipped engine), B1 (`TASK_OPENFIRST=1`), A2 (shipped), B2. Measure: new distinct functions after the first
sample, and universes at seven inputs or more at the end. The two A runs are the A/A noise of this design.

**What each outcome decides:**
- Both B above both A by more than the A/A gap, with more universes opening: a registered set of this design (or of fresh long pairs)
  is written next, with the decision made there.
- Otherwise: the knob is removed and opening is not the lever for a mature field (recorded as a design null, one saved field).

## Amendment (before B1 ran)
The first two A runs did not complete: `a1` crashed its page four minutes in, and `a1b` (memory logged) was stopped by the job limit
at 16 minutes. Both ran the engine before #500. A1 is `a1c`: #500's engine (byte-identical world), 1,300 s, complete. All later runs
are 1,300 s on #500's engine. B is that engine with `TASK_OPENFIRST` defaulting to 1.

## Result
A1 (`a1c`) 8,307,564 new functions on 70,544 ticks; B1 7,550,179 on 68,919; A2 10,405,151 on 80,844. Universes at seven inputs or
more: 5 at the start, 5 / 5 / 6 at the end. **B1 is below both A runs, so "both B above both A" cannot hold: the knob is removed**
and B2 was not run. **The design's A/A gap is 1.25x** (A2 against A1, same engine, same saved state): a mature restart is no quieter
than a fresh pair of fields.
