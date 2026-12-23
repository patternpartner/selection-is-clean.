# #671: the building ruler in the engine (TASK_BPROBE, counters only, off by default)
#667's probe, sampled (1 key in 2^TASK_BPSH, default 256) and not saved, so it reads one load (one leg). Digests unchanged with it off AND on
(c1e71539 both; 8-input 29cb61e7). Calibrated against probe-build3 on the same world (8 inputs, SEED 11, 1,500 ticks, 1 in 64): deep new
functions 5,095,762 in both; share of deep functions' halves recorded 0.279 (sampled) against 0.287 (exact); all functions 0.135 against
0.137. Fields: `sim.worker.js` passes ev.bN, bH, bdN, bdH; a 4-minute `#long` smoke on x-bp.html (default 1) reads them (estimates noisy where
bdN is small: one sampled half can be reused by thousands). Use: an engine copy with the default at 1, read bdH x 256 / (2 x bdN) leg by leg.
The question for a night: does the share of what deep functions build on that the world itself recorded RISE over hours (building that
accumulates), hold, or fall?
