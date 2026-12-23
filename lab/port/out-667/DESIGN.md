# #667: is what is new built from what is known? (a ruler, not a knob)
probe-build.js: at oLog (where a function joins the lifetime record) split every new function of span >= 6 on its top input and ask whether each
half is already in the universe's lifetime record. World-identical (TASKS digest c1e71539 with the probe).
First design (opening worlds, 8,000 ticks, SEED 11-13 + shuffle): lost at 3,000-4,000 ticks to a container restart (files open-*.jsonl).
Read so far: share with a known half 0.87-0.98 at 6 inputs, 0.71-0.79 at 7, 0.32-0.40 at 8 (both halves known 0.06-0.12); the shuffled
world never opened past 5 in 8,000 ticks, so it is no control for an opening world.
Second design: 8 inputs from the start (TASK_N0=8 TASK_NMAX=8), SEED 11-12, shipped and TASK_SHUFFLE, 5,000 ticks.
- Building: the share with a known half RISES with time in the shipped world and sits above the shuffled world's.
- Search: the shares are level with the shuffled world's, or fall.

## Second design RESULT, and why it cannot be read yet
Shipped (8 inputs, SEED 11, 12): share of new functions with a known half falls from 0.51-0.60 at tick 500 to 0.12-0.14 and HOLDS there
to 5,000 ticks (both halves known ~0.01); ~6.3-7.2M new a 500 ticks. Shuffled: 0.53-0.67 throughout (both 0.15-0.21), 20-77k new a window.
**Confound: the engine's record is bounded** (`TASK_SEENMAX` 4M in two generations): at 7M new a window `seen5Has` remembers ~1,000 ticks,
while the shuffled world's record holds its whole history. So the shipped world's low share may be forgetting, not search.
Third design: probe-build2.js keeps its own unbounded record (open-addressed uint32, 2^27 slots; 32-bit keys, so a false "known" is about
setN/2^32, ~1% at 40M). Same worlds, 3,500 ticks. World-identical (c1e71539).

## Third design RESULT (unbounded record)
Shipped, 8 inputs: share of new functions with a recorded top-input half 0.160-0.194 (SEED 11) and 0.161-0.187 (SEED 12) from tick 1,500
to 3,500, rising slowly as the record grows (38-39M keys; a false "known" is ~1%); both halves 0.028-0.036. The bounded record read 0.12-0.14,
so forgetting was a small part. Shuffled: 0.58-0.63, both 0.15-0.19, ~30-70k new a window. In absolute numbers the shipped world makes
~1.2M new functions a window on a recorded half against ~25k, so it builds on its record ~50x more, but 81% of what it finds is new at its
top split: most novelty is not two recorded parts joined.

## Fourth read: split by depth (probe-build3.js), fixed 8 inputs, 3,000 ticks
Shipped SEED 11 / 13 from tick 2,000: of the DEEP new functions (grade under a quarter of noise for their span, a third of what is new),
36-44% have a recorded top-input half (6-10% both), rising slowly (0.409 -> 0.435; 0.273 -> 0.422 from tick 1,500). Of the REST, 2.5-5%
(both ~0.1%). Shuffled: deep 0.63 (both 0.21) on 40-50k new a window, nearly all of its novelty deep. So in the selected world depth comes
with building on recorded parts and the shallow two-thirds is built from nothing recorded; ~1.0M deep functions a window on a recorded half
against ~25k shuffled.

## Fifth read: the grade of the reused halves (probe-build4.js), fixed 8 inputs, 3,000 ticks
Of recorded halves reused by deep new functions: 94.8-97.0% deep, 3.0-5.2% between a quarter and a half of noise, 0.000 above (SEED 11,
12). Deep builds on deep. This refutes #670's first explanation (stepping stones).
