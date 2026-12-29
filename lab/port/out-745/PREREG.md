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

# #745b: MODES' ecology and what it pointed at (design, 29 Dec)

`lineage.js`: in a grown universe (B-L5-u0) 1,557 different circuits; after one generation 603 have descendants, after four 31, after eight 5, after sixteen 4: one a region. The entropy of the lineages falls to 2.000 bits: the four regions I set, and nothing else. **MODES' ecological hallmark is not met by itself here; it is as large as I made it.**
A region coalesces in five to eight generations, so what 400 creatures find in a generation is kept only where one of them found it. `merge.py`: a child has the ablest's circuit and, each in its place, what the second ablest's last 256 places have that its own have not (a merge of two versions of one file, not chromosomes: #713's loss was fifteen empty ones, #812 found the second parent itself worth 1.85x).
Alone it did nothing to skills held (0.99x) and 1.54x to new kinds; four times the tries for new asks (1,600 a look, 4,096 open) alone 1.44x and 1.39x; together 1.76x and 2.19x (second seed 1.83x and 2.04x). Two limits in series again (#563, #600). 540 ticks, circuits alone.

**Reading, 29 Dec 05:20 UTC (`modes-T.txt`, `fit.txt`): UNBOUNDED AT THIS HORIZON by the rule above.** One site in 100, the ablest creature of each region, 12 points a universe (legs 0, 4, 8 ... 45). Informative sites 78,463 to 309,525 (u0) and 73,750 to 303,150 (collective); a straight line of 5,066 and 5,226 a leg, second half 5,077 and 5,052; power law's exponent 0.975 in both. The two models fit alike (AIC 2.0 and -1.4), and the bounded one puts its ceiling at 34 and 16 times the value at leg 45.
Beside it: the share of a circuit that is informative stays 0.48 to 0.52 while it grows 3.7 times; an informative site lost takes 264 skills with it at the start and 464 to 474 at the end.
What it is not: a running field (it is the circuits' part of the engine alone on a saved universe), and not a proof for later than fifteen hours. The caps it can meet: 1,000,000 instructions a circuit (at 595,000 now), 262,112 asks a region (580,000 mastered of 1,048,448 in the universe).
