# #745: is an organism's INFORMATIVE complexity bounded? (written 29 Dec before any curve was read)

The outside standard: MODES (Dolson, Vostinar, Wiser, Ofria 2019). Complexity = the number of sites of a genome whose replacement by nothing costs it fitness; bounded or not is decided by which model fits best, not by eye.
Reader: `lab/port/modes.js` (agrees with brute force, `check.js`). One site in 50 tried, one creature of each region, both universes (u0, collective) of the registered `#744` runs' arm T (the shipped engine, circuits alone, 1,530 ticks a leg, a reload a leg), legs 0, 3, 6 ... 45, about fifteen hours of field time.
Seen before this was written: S-L0-u0 57,310 of 118,019 and B-L5-u0 59,190 of 162,425, the second with a fault in the reader (keys past twelve inputs), so not a reading.

Fit to each curve, by least squares: hyperbola a+b t/(t+c) (bounded), power a+b((1+t)^c - 1) with c free up to 1.5 (unbounded), as the LTEE papers do; compare by AIC (same number of parameters, so by the residual).
- **Unbounded at this horizon** when in both universes the power law fits better by AIC 10 or more, or both fit within 10 of each other and the hyperbola's own ceiling lies at more than 5x the value at leg 45.
- **Bounded** when in both the hyperbola is better by 10 or its ceiling is under 2x the value at leg 45.
- else open.
What follows: unbounded goes into the claim (README) in these words with its horizon. Bounded: growth in skills is then breadth on a fixed amount of information, and the next mechanism has to be about what a circuit can carry (what errors take away), not about what it is asked. Open: the same reading on the measuring session's field to leg 30.
Beside it, not ruled on: the share of sites that are informative, and skills lost per informative site (how much is built on each).
