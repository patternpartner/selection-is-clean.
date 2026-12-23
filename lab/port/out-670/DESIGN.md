# #670: refusing pay at a QUARTER of noise in the phone world, from #667's depth split
#667: in the 8-input world the deep third of what is new (under a quarter of noise) is built on recorded parts 36-44% of the time; the
other two-thirds (between a quarter and a half, paid under today's TASK_ZREFUSE 50) 2.5-5%, built from nothing kept. #659 at 12 inputs, one
mature run: quarter line count 0.88x, deep 1.20x. Node design, opening to 8 inputs, 4,000 ticks, SEED 11-13, against the shipped world:
if deep (zQ) per CPU-second is ahead on 3 of 3 by > 1.2x with count not below 0.6x, register a phone field set; otherwise record.

## RESULT: no, by far
Quarter line against the shipped world: count 0.14 / 0.19 / 0.06x, deep (zQ) 0.15 / 0.46 / 0.12x, deep per CPU-second 0.18 / 0.51 / 0.16x;
refused outputs 2.7-3.4x. Refusing the shallow two-thirds starves the deep third: what the deep functions build on is mostly the shallow
functions the world paid for. Recorded, no set.
