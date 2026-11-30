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
