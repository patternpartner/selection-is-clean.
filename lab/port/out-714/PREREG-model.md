# #714, model part: A WORLD WHOSE REGIONS ASK FOR DIFFERENT THINGS (registered 25 Dec 13:39 UTC; seeds 1 and 2 seen, 101-106 not)
Every universe is one kind of creature (#697), because the world has one job. #706 got two kinds by paying the rare, and each creature could do a tenth less. Design here (`design1-5.txt`): a quarter of the creatures (425) learns nearly as much a head as 1,700 do, so four populations beside each other cost each creature little.
**The rule**: the world is cut in four regions of equal numbers. Each region keeps an ask list of its own, grown as today out of what a tenth of ITS creatures can do; a creature is paid by its own region's list; its circuit's parent is the most able of seven from its region, or with odds 0.02 from anywhere. Two regions may come to ask for the same thing.
**Arms** (engine settings: 512 asks a list, CAPL 1000, MU .002, R 4, TOUR 7; 300 generations, a night), seeds 101-106: ONE (today); FOUR; LONG (one region with a list of 2,048, the control for a longer list); GROWN (today until generation 100, then four regions, each ask of the old list dealt to one of them).
"A universe does" = different asks a tenth of some region's creatures can do, counted once.
1. MORE THINGS: FOUR's universe does at least 2x ONE's at 300, on 5 of 6 (design 2.5 to 3).
2. NOT ONLY EASY ONES: grade sum of those at least 1.4x ONE's, geometric mean (design 1.9).
3. A CREATURE IS NOT POORER THAN THIS: things it does at home at least 0.8x ONE's, geometric mean (design 0.84 to 1.02).
4. THEY ARE KINDS: a creature does at least 1.5x as many things of its own region's list as of another's, on 5 of 6.
5. NOT JUST A LONGER LIST: FOUR's universe does at least 1.5x LONG's, on 5 of 6.
6. A GROWN WORLD: GROWN's universe does at least 1.4x ONE's at 300, on 5 of 6. Decides only what happens to saved universes: fails, and they stay one region.
1 to 5 hold: a field pair of its own registration (if #814 finds that creatures mostly stay where they are born; if not, a region has to be inherited and the model is asked again). Any fails: not built.

## RULED 25 Dec 13:43 UTC: ALL SIX HOLD (`rule-model.py`, `decision.txt`)
1. 2.32 to 3.09x, 6 of 6. 2. Grade sum 2.97x. 3. A creature does 0.94x at home (0.88 to 1.00). 4. Home over away 1.56 to 2.30, 6 of 6. 5. Over one region with a list four times as long 1.59 to 2.44x, 6 of 6. 6. A grown world split at generation 100 1.51 to 1.82x, 6 of 6 (a creature's own count halves, because it is now paid for a quarter of the old list).

**The ruler checked after the ruling** (`same-heads.txt`): "a tenth of a region" is 43 creatures and "a tenth of the universe" 170, so part of the 2.5x was an easier bar. With the same 43 creatures asked in every arm: FOUR over ONE 2.06x (1.70 to 2.30), 6 of 6 above; over LONG 1.45x (1.24 to 1.74); with 170 asked everywhere 2.5x. The effect stands; the field is read on equal heads.
