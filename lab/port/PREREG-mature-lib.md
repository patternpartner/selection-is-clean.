# #525 - A LIBRARY OF ESTABLISHED FUNCTIONS (`TASK_LIB`, `TASK_LIBW`): mature-field test

**Why.** #510-#511 found that functions which come to carry usage (paid 50+ times in a later 1,000-tick window) arrive only when an
input opens, and the 12-input ceiling (binding by 2.5 hours in a field since #516) ends the openings. Node, `TASK_N0=12` (a world at
the ceiling from tick 0), `probe-activity.js`, 6,000 ticks, cohorts established after the first (seeds 11 / 12 / 13):
- shipped world: 17 2 1 0 / 2 0 1 3 / 36 2 0 0
- `TASK_LIB=4` (income-ranked, window 1,000): 91 112 112 51 / 105 78 91 33 / 81 41 53 34
- `TASK_LIB=4 TASK_LIBW=300`: 15 38 34 26 / 11 29 45 29 / 31 134 89 18
Distinct functions found (seen) on/off: 1.048 / 1.002 / 1.076 (window 1,000); 1.19 / 0.96 / 1.03 (window 300). Node counts are
mostly draw order (#397), so the count is decided in a field.
The first version ranked the library by payment COUNT: the top four in every window were complements of one input (a one-NAND
function the trivial filter does not refuse, paid ~5,800 times a window) and nothing changed (seeds 11/12: 20 3 1 0 / 12 15 6 4).
Ranked by income, the library holds 12-input functions of grade 52-248 and 3-5% of payments are built on a library word.

**Mechanism.** Every `TASK_LIBW` ticks a universe's library becomes the `TASK_LIB` (at most 4) functions whose pools paid out most in
the window just ended. An INPUT whose source operand is 8-11 (|src| mod 12) loads library entry (that - 8) mod L instead of the next
input (a third of INPUTs; until the first library exists they are ordinary inputs). The library is not saved; a reload rebuilds it in
one window. `TASK_LIB=0` is the shipped world byte for byte (digests `b1632060`, `98bd1a47`).

**Design.** As #523/#524: copies of #516's wf2-wfix field, alone, port 8962, 1,300 s, union from its chain. A universe runs about
2,360 ticks in that time, so the field arm uses the 300-tick window (the library exists for ~87% of the run).
B = today's engine with defaults `TASK_LIB` 4, `TASK_LIBW` 300. A = today's engine (`TASK_LIB` 0), which is byte-identical to the
engine #524's C runs ran (same container, same day), so A = those three runs (25,868,657 / 25,788,086 / 24,681,831) plus one fresh
A run in this set. Order: B1 A4 B2 B3. Measure: distinct functions added to the union.

**Rule (as #507/#523/#524).** **SHIP** (`TASK_LIB` 4, `TASK_LIBW` 300) if mean(B) >= 1.05 x mean(A over its four runs) AND all three
B runs are above mean(A). Otherwise the knobs are removed. If the fresh A4 differs from the mean of the three #524 C runs by more
than 5%, the reuse is void: run A5 and A6 and rule on A4-A6 alone. Reported, not ruled on: ticks, inputs held, library loads.

## Runs
| run | functions added | ticks |
|---|---|---|
| B1 | 27,320,221 | 65,980 |
| A4 | 26,729,318 | 70,966 |
| B2 | 28,221,070 | 67,024 |
| A5 | 26,460,069 | 65,033 |
| B3 | 25,571,951 | 62,080 |
| A6 | 24,585,123 | 61,225 |

A4 is 1.0504x the mean of #524's three runs (25,446,191): past 5%, so by the rule above the reuse is VOID (the machine runs faster
today: 71k ticks against 61-65k). A5 and A6 are added; the order continues B2 A5 B3 A6 and the rule is applied to A4-A6 against B1-B3.

## Result
Mean B / mean A(4-6) = 27,037,747 / 25,924,837 = **1.043x**, under 1.05, and B3 (25.57M) is below mean(A). **NOT SHIPPED; `TASK_LIB`
and `TASK_LIBW` removed** (the engine is `e9d4aa5a0072` again, #524's). Reported, not ruled on: per tick 1.054x (B 195,084 ticks, A
197,224). The node establishment result stands as measured: at the 12-input ceiling a library of the world's highest-income functions
brings establishment back between openings. In a 22-minute restart of a mature field it did not buy 5% more distinct functions.
