# #655 design (node): is a FRESH desktop field's opening transient noise-dominated under PUB 2?

#652 found PUB 2 divides structured novelty by 10-15 at 8 inputs (coin-flip 256-bit tables are easy to make); #653 found it raises
structure by a quarter in a MATURE 12-input field. A fresh default field (TASK_NMAX 12, PUB 2) spends its first tens of minutes at
5-9 inputs, where the 8-input result should apply, and #639-#640 shipped PUB there on fresh-field COUNTS (1.82x, 1.71x).

Arms: default (PUB 2) and TASK_PUB=0, 5,000 ticks, seeds 11-13, read zLo, count, inputs held.
- PUB 0 zLo >= 1.5x on 3 of 3: build TASK_PUBN (PUB only once a universe holds more than N inputs; default off, byte-identical),
  screen N in node, then a registered fresh-field set on zLo with count beside it.
- Otherwise: fresh fields keep PUB 2 from the start; record it.
