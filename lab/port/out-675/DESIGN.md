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
