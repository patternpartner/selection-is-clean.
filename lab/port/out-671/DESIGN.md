# #671: the building ruler in the engine (TASK_BPROBE, counters only, off by default)
#667's probe, sampled (1 key in 2^TASK_BPSH, default 256) and not saved, so it reads one load (one leg). Digests unchanged with it off AND on
(c1e71539 both; 8-input 29cb61e7). Calibrated against probe-build3 on the same world (8 inputs, SEED 11, 1,500 ticks, 1 in 64): deep new
functions 5,095,762 in both; share of deep functions' halves recorded 0.279 (sampled) against 0.287 (exact); all functions 0.135 against
0.137. Fields: `sim.worker.js` passes ev.bN, bH, bdN, bdH; a 4-minute `#long` smoke on x-bp.html (default 1) reads them (estimates noisy where
bdN is small: one sampled half can be reused by thousands). Use: an engine copy with the default at 1, read bdH x 256 / (2 x bdN) leg by leg.
The question for a night: does the share of what deep functions build on that the world itself recorded RISE over hours (building that
accumulates), hold, or fall?

## Mature 12-input field (restart of sw601/prof, alone, 1,300 s): share of halves recorded within the load ~0.019, FLAT
0.0179 at 5 minutes, 0.0200 at 10, 0.0193 at 15, 0.0185 at 21 (168M new functions of span >= 6 read; the in-load record grows throughout).
Per universe 0.000-0.057. At 12 inputs the deep split is empty: the engine's grade stops at 255 and a quarter of noise is 952, so bdN = bN.
Against the 8-input node world (~0.29 within 1,500 ticks, rising) building on recorded halves at 12 inputs is about fifteen times rarer and
does not rise within a leg. One run.

## Fresh desktop field (alone, 1,300 s): the share of halves recorded within the load FALLS WITH WIDTH
By inputs held at 21 minutes: 6 inputs 0.85 (21 universes), 7 inputs 0.61 (5), 8 inputs 0.60 (1); earlier, 6 inputs 0.83-0.96. The mature
12-input field: 0.019. (Deep estimates above 1 are the sampled estimator's variance: one sampled half can carry thousands of functions.)
Building on recorded parts is the common case at 6-8 inputs and rare at 12. One field each.

## smoke.sh slice 1/3 after the sim.worker.js change: 23 ok, 1 failing (reach-test's "#178: not just a copy of the slot count")
Pre-existing: the engine before #671 fails the same row with the same values (slots [1] atoms [1]); the row has flipped by engine before
(OEE-NOTES #220f sorting). Not caused here.
## smoke.sh slice 2/3: 22 ok, 2 failing inside the suite (pool-test "refuses its neighbours" 0 vs 0; layers-test's two timing rows 40 vs 29)
Alone: pool-test 27/1 (a different row), then 28/0, 28/0; the engine before #671 28/0, 28/0. layers-test alone 49/0 on both. Throughput rows
under the suite's own load, as CLAUDE.md records; not caused by the sim.worker.js change.
## smoke.sh slice 3/3: 25 ok, 0 failing. Whole pass after #671: 70 ok; the 3 failures inside the suite pass alone or are pre-existing.
