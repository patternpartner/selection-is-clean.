# #655 design (node): is a FRESH desktop field's opening transient noise-dominated under PUB 2?

#652 found PUB 2 divides structured novelty by 10-15 at 8 inputs (coin-flip 256-bit tables are easy to make); #653 found it raises
structure by a quarter in a MATURE 12-input field. A fresh default field (TASK_NMAX 12, PUB 2) spends its first tens of minutes at
5-9 inputs, where the 8-input result should apply, and #639-#640 shipped PUB there on fresh-field COUNTS (1.82x, 1.71x).

Arms: default (PUB 2) and TASK_PUB=0, 5,000 ticks, seeds 11-13, read zLo, count, inputs held.
- PUB 0 zLo >= 1.5x on 3 of 3: build TASK_PUBN (PUB only once a universe holds more than N inputs; default off, byte-identical),
  screen N in node, then a registered fresh-field set on zLo with count beside it.
- Otherwise: fresh fields keep PUB 2 from the start; record it.

## RESULT (node, 5,000 ticks; worlds reached 9-10 inputs)

| seed | count PUB 2 / PUB 0 | structured (zLo) PUB 2 / PUB 0 | structured share PUB 2 / PUB 0 | inputs held |
|---|---|---|---|---|
| 11 | 113.1M / 54.8M | 2.54M / 38.60M (15.2x) | 0.022 / 0.704 | 10 / 10 |
| 12 | 137.5M / 40.5M | 1.95M / 26.91M (13.8x) | 0.014 / 0.664 | 10 / 9 |
| 13 | 115.3M / 53.8M | 4.54M / 33.03M (7.3x) | 0.039 / 0.614 | 10 / 10 |

Under PUB 2 a fresh desktop world's opening transient is 96-99% coin-flip tables, as the phone world was, and the mean grade of
what it is paid for sits at the 255 ceiling (251-254, against 100-179 under PUB 0). By the table: build TASK_PUBN (done; default 0,
digests 33b7d79c and 2d79dabd unchanged, TASK_PUBN=12 at 12 inputs equals TASK_PUB=0), and register a fresh-field set:
`PREREG.md`.
