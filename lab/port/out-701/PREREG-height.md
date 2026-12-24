# #701, the model again: DOES THE LADDER GET TALLER ONCE STALE ASKS ARE DROPPED? (registered 14:40 UTC; #800 showed breadth growing and the top level stopping by the fifth tenth on 5 of 6 seeds)
**Read off the code, not yet tested**: at most M/2 asks may stand unmet and an unmet ask is never dropped, so the hard ones collect until nothing new is asked. OLDG=g drops an ask unmet for g generations.
**Design** (seeds 1, 11, #800's line of arguments, GENS=1000): OLDG = 0, 20, 60, 200, 600. Pick the g with the highest top level at the end (mean of the two; a tie goes to the larger "a creature does").
**Decision** (seeds 31-36, GENS=2000, OLDG=0 against the picked g, and MODE=2 at the picked g)
- THE LADDER GROWS TALLER if the top level at the last tenth is above the fifth tenth's on 5 of 6 seeds and above OLDG=0's last on 5 of 6, with "a creature does" at least 0.8 of OLDG=0's on the mean.
- Pass: the engine arm gets the same rule after pair F3, registered as its own pair. Fail: say that the asking world grows wide and not tall, and look for what else holds it.
