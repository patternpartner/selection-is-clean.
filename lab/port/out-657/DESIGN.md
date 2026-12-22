# #657 design (node): the value rule at twelve inputs

#656 refuses pay at half of a coin-flip table's grade. At 8 inputs that line (117) is under the pay ceiling (255), so it removes the
pay for noise. At 12 the line is 1,904 against a ceiling of 255: noise and structure are paid the same, and the refusal needs the
grade computed up to 1,904 (dearer ticks). #580's night at 12 inputs graded 0.81 of noise late. Question: at 12 inputs, does refusing
at half (or a lower line) raise the deep-structured finds, and what does it cost per tick?
Arms (TASK_N0 12, TASK_NMAX 12, 4,000 ticks, EVERY 500): base; ZREFUSE 50; ZREFUSE 25. Seeds 11-13. Read per window zLo, zQ, count, ms.
- ZREFUSE >= 1.5x zQ per CPU-second late on 3 of 3: a mature 12-input restart set (out-653's rig) with zQ primary.
- Otherwise: the value rule is a phone-world rule; record it.

## RESULT (node, 12 inputs from the start, 4,000 ticks; last 500-tick window)

| seed | base share late | deep (zQ) base / r50 / r25 | window seconds base / r50 / r25 | zQ per CPU-second r50 / r25 vs base |
|---|---|---|---|---|
| 11 | 0.21 | 1.2 / 9.0 / 11.4M | 132 / 157 / 135 | 6.3x / 9.3x |
| 12 (new host) | 0.96 (no decay yet) | 10.4 / 7.4 / 12.7M | 181 / 224 / 187 | 0.57x / 1.18x |
| 13 | 0.26 | 0.9 / 8.9 / 10.3M | 133 / 197 / 148 | 6.7x / 10.3x |

By the table: 2 of 3, not 3 of 3, so "otherwise": no 12-input set from this design. But the miss is a HORIZON miss: seed 12's base had
not decayed by 4,000 ticks, so there was nothing to rescue, and refusing at a quarter was still not worse there (1.18x). Where the base
decayed, both lines held deep finds at 9-11M a window against ~1M. At 12 inputs refusing at a quarter is cheap (the grade's search stops
at 952) and never worse; at 8 inputs the same quarter starved the world (#656: the line is 58). A desktop field crosses 6-11 inputs on
its way up, so any desktop rule has to pass through both: #658 is a fresh desktop design pair at 50.
