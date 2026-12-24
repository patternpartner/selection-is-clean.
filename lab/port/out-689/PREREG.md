# #689: AS PROGRAMS GROW, DOES WHAT THEY DO GROW? (registered 04:54 UTC, after two design runs on seed 1, which do not count)
**Why.** Programs lengthen all night (#591, #686: about 16 to 23+), and length buys running time. If the added instructions carry function, creatures here are growing in functional complexity, which CLAUDE.md says they do
not (#389, #438c). If not, the growth is padding that buys time.
**Measure** (`knock.js`): a living creature from the top quarter of earners; each instruction in turn replaced by COPY(0,0), a step that changes nothing, so running time is equal; 20 creatures a knock-out and 12 x 20
unchanged copies, among ordinary residents, 250 ticks. NEEDED = income under 0.90 of the unchanged, or birth requests under half. Null spread about 0.04, so 0.90 is past two and a half of them.
**Saves**: one lineage of fields, today's rules: 63, 126, 189, 252, 315, 378, 504 minutes. Three universes, seeds 2, 3, 4: 63 creatures.
**Rule**, on the mean number NEEDED per universe, late (378 and 504) minus early (63 and 126):
- CREATURES GROW if it is at least +3 on average and above 0 in all three universes.
- PADDING if programs grew by at least 4 instructions and NEEDED grew by less than 1.5.
- Else: PARTLY, with the share of added length that is needed.
**Leads to**: GROW, the claim is made for one field and the same goes to #590's night. PADDING, the next mechanism is about what length is given for free, and depth of circuit, not length, is what must be paid.
**Limits**: a single knock-out misses instructions that back each other up, so NEEDED is a floor; three creatures a universe; income only, over 250 ticks. Design runs: hour one 9 of 14, hour eight 10 of 24.

## AMENDMENT 05:05 UTC, with 24 of 63 runs read: the birth half of NEEDED is undefined for a parent that never asks
Three creatures came out needing every instruction (18/18, 20/20, 25/25). Their unchanged copies asked for no birth in the 250 ticks, so "under half the requests" compared nothing with nothing. The birth clause now counts only
where the median knock-out still asks at least half as often as the unchanged. The income clause and every line of the rule are as they were; the income count alone is printed beside the ruling.

## RESULT (05:19 UTC): PADDING by the rule. NEEDED late minus early -0.50 / -3.00 / -1.00 (mean -1.50) while length grew 6.00 / 7.83 / 5.83
By age: length 15.3 17.4 18.6 20.3 21.8 22.1 23.8; needed 10.6 10.4 10.6 10.4 9.4 10.0 8.0; under 0.95 11.8 13.3 13.9 13.4 12.2 13.2 12.8; fatal (under half) about 3 throughout. By income alone -1.22.
## A CHECK ON IT, written 05:22 UTC before it ran: SPREAD THIN OR IDLE?
In a long program the same work may be shared by more instructions, each worth under 10%, and a single knock-out calls all of them idle. So `trim.js` switches off EVERY instruction found idle, together, running time kept
(63, 126, 378, 504 minutes, the same 36 creatures), 50 copies against 6 x 50 unchanged.
- PADDING STANDS if the late creatures (378, 504) keep at least 0.85 of their income on average.
- SPREAD THIN if they keep under 0.70: the added instructions do work and NEEDED undercounts it; the ruling above is withdrawn. Between: say how much each half is.

### Read (05:34 UTC): SPREAD THIN. PADDING IS WITHDRAWN.
```
  63 min n 9 len 15.3 | switched off (<10% each) 4.8 income 0.545 taken out 0.463 | (<5% each) 3.6 income 0.877 taken out 0.726 | per run 0.999 0.725 0.999 0.082 0.888 0.078 1.009 0.06 0.063
 126 min n 9 len 17.4 | switched off (<10% each) 7.0 income 0.490 taken out 0.390 | (<5% each) 4.1 income 0.889 taken out 0.746 | per run 0.392 1.011 0.946 0.079 0.081 0.987 0.588 0.283 0.045
 378 min n 9 len 22.1 | switched off (<10% each) 12.1 income 0.511 taken out 0.391 | (<5% each) 8.9 income 0.865 taken out 0.649 | per run 0.737 0.728 0.784 0.533 0.129 0.28 0.486 0.403 0.517
 504 min n 9 len 23.8 | switched off (<10% each) 15.8 income 0.204 taken out 0.138 | (<5% each) 11.0 income 0.549 taken out 0.407 | per run 0.283 0.62 0.749 0 0 0.113 0.014 0.014 0.046
```
Late creatures keep well under 0.70 with every idle instruction off together, so single knock-outs undercount what does work. The youngest fall too (0.55), so the undercount is at every age and larger late. #690 asks it properly.
