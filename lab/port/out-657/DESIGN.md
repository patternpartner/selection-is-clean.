# #657 design (node): the value rule at twelve inputs

#656 refuses pay at half of a coin-flip table's grade. At 8 inputs that line (117) is under the pay ceiling (255), so it removes the
pay for noise. At 12 the line is 1,904 against a ceiling of 255: noise and structure are paid the same, and the refusal needs the
grade computed up to 1,904 (dearer ticks). #580's night at 12 inputs graded 0.81 of noise late. Question: at 12 inputs, does refusing
at half (or a lower line) raise the deep-structured finds, and what does it cost per tick?
Arms (TASK_N0 12, TASK_NMAX 12, 4,000 ticks, EVERY 500): base; ZREFUSE 50; ZREFUSE 25. Seeds 11-13. Read per window zLo, zQ, count, ms.
- ZREFUSE >= 1.5x zQ per CPU-second late on 3 of 3: a mature 12-input restart set (out-653's rig) with zQ primary.
- Otherwise: the value rule is a phone-world rule; record it.
