# #675: a creature keeps listening to someone it has heard (TASK_PAL)
Two measured results point here. #674: hearing random strangers finds 1.17x the functions and 0.86x the DEEP ones. #614: creatures that stay
among the same neighbours find about twice as much per tick as those that roam. And the probe (probe-pal.js, node, 8 inputs, two seeds):
40 ticks on, the nearest creature in a sector is the same one 9-53% of the time, while 96-99.8% of the old ones are alive within two cells.
TASK_PAL=1: per sector, a creature keeps the one it last heard, by identity, while it lives within two cells; a quiet partner is kept and
the nearest is asked for that read. Off: all four digests unchanged. On (node, 1,500-2,000 ticks): 90-95% of reads go to a known partner.
Design pair: the phone world (`#long`), chained legs of 1,260 s, both arms at once on two cores each. Legs 2-3 pooled, per real minute:
- deep (zQ) B/A >= 1.10 with count >= 0.90 and no universe under 500 creatures: register a decision set of three fresh pairs.
- deep below 0.90, or count below 0.80: no; remove.
- between: level; remove (a mechanism that buys nothing is decoration).
Predicted from #674: deep up, count level or down. If deep falls, the reading that a stable neighbourhood is what builds is wrong.

## RESULT: no; TASK_PAL removed (engine back to e03d20c2b36c exactly)
Legs 2-3 pooled, partner kept against today: count 1.10x, deep 0.82x (line 0.90), payments 1.36x. Per leg deep 0.65 (leg 1), 0.69, 0.96. The
prediction (deep up) was wrong. Today's world against itself across #674 and #675, same legs, same host: count 1.21x, deep 1.21x: a phone
pair's TOTALS cannot resolve 0.82 or #674's 0.86. The SHARE of new functions that is deep is much steadier: base 0.363 and 0.363, strangers 0.269,
partner 0.270 (chosen after seeing it: a lead, not a ruling).
