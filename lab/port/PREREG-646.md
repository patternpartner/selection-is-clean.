# #646 — the population cap at the input ceiling only (`TASK_POPMAX` 1,200 + `TASK_POPCEIL` 1): registered before any of its runs
#644-#645 (designs, not deciding): capped at 1,200, a mature 12-input field found about 1.10x in the last 10 minutes (pooled, 3 capped runs
against 4 shipped, capped SD 10%, shipped SD 2.3%), and a fresh field lost (0.874) while it opened. `TASK_POPCEIL` 1 engages the cap only in a
universe at its last input where `TASK_NMAX` > 8. Checked: off, every shipped digest unchanged; on, TASKS (7 inputs) `33b7d79c` and 8 inputs
`6ab6fff9` unchanged (below or outside the gate), 12 inputs `5f829cd2`. So a fresh field and the phone world are the shipped world until a
universe reaches 12 inputs (#580: 27 of 27 by leg 12 of a night), and only the mature regime decides.
**Design:** four A and four B mature restarts from copies of `/home/user/sw601/prof`, 1,200 s each, alone, one host, `UNION=bits`, order
A B B A B A A B. A = main (sha per run), B = the engine copy defaulting to 1,200 and 1 (sha in `out-646/x-B.sha`).
**Primary:** S over the last 10 minutes (sample 600 s to the end), pooled ratio mean(B)/mean(A), and Welch t on the eight values.
**SHIP** if the ratio >= 1.05, t >= 2.0, and z255 (whole run) pooled ratio >= 0.95. **NOT SHIP** otherwise; ratio under 1.00 removes both
knobs. A host change mid-set (`uname -r` or ticks a minute off by >15%) voids the runs after it, and they are repeated.
**Reported:** ticks, creatures, establishment, the 8 values.
