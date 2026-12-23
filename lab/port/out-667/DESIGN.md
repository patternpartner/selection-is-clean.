# #667: is what is new built from what is known? (a ruler, not a knob)
probe-build.js: at oLog (where a function joins the lifetime record) split every new function of span >= 6 on its top input and ask whether each
half is already in the universe's lifetime record. World-identical (TASKS digest c1e71539 with the probe).
First design (opening worlds, 8,000 ticks, SEED 11-13 + shuffle): lost at 3,000-4,000 ticks to a container restart (files open-*.jsonl).
Read so far: share with a known half 0.87-0.98 at 6 inputs, 0.71-0.79 at 7, 0.32-0.40 at 8 (both halves known 0.06-0.12); the shuffled
world never opened past 5 in 8,000 ticks, so it is no control for an opening world.
Second design: 8 inputs from the start (TASK_N0=8 TASK_NMAX=8), SEED 11-12, shipped and TASK_SHUFFLE, 5,000 ticks.
- Building: the share with a known half RISES with time in the shipped world and sits above the shuffled world's.
- Search: the shares are level with the shuffled world's, or fall.
