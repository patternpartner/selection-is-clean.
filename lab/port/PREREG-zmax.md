# #505 — the grade's ceiling (`TASK_ZMAX` 255 -> 65535) in a mature field (design, written before any run)

**Why:** #503/#504: from about three hours into a field the deepest new functions grade 255, the ceiling of the one-byte grade table,
and the 90th percentile of what is new sat there for the rest of the night. A function's pool is `TASK_CAP x grade x ZREF/oZE`, so
past 255 a deeper function pays no more (late in the night at most about twice the mean). Nothing short of hours reaches the
ceiling, so a 20-minute fresh field cannot see this change.

**Design (`mature-run.sh`, #499's):** every run restarts a copy of #493/#504's field at about eight hours, alone, for 1,300 s. Runs in
order: A1 (shipped), B1 (`TASK_ZMAX=65535`), A2, B2. Measure: new distinct functions after the first sample (the count), and the
number of new functions whose recorded grade is 255 (the record holds min(255, grade), so this counts what reaches the old ceiling).
#499 found this design's A/A gap is 1.25x.

**What each outcome decides:**
- Both B above both A on the count by more than the A/A gap of this set: a long pair of fresh fields (both past four hours) is
  registered next, and the default moves only on that.
- Both B below both A by more than the A/A gap: the ceiling is doing work (it bounds what depth earns); the knob is removed and that
  is recorded.
- Otherwise: inconclusive at this design; the knob is removed, the ceiling stays, and it is recorded as not resolved by a restart
  design.
