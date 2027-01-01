# #901: DOES WHAT AN ORGANISM CAN BE GROW WITH THE ROOM IT IS GIVEN?
Registered 07:15 UTC,  1 Jan 2027. Seen before: a timing run (two legs at 50,000 and 400,000 from L4-u0, seed 1), which the runs below do not use.
**Why.** #900: at its fixed size (#780) an organism stops getting better. Any world in a finite machine has such a ceiling; the question that can be answered is whether the ceiling moves with the machine. (Channon asks this of Geb, Artificial Life 2019, "Maximum individual complexity is indefinitely scalable in Geb": known to me by title, the paper could not be opened, nothing here rests on it.)
**Runs.** The shipped engine's circuits alone (ask-sim.js, BURST=45, legs of 1,530 ticks, a reload after each, a new seed a leg) from #784's L4-u0 and L4-collective. TASK_ASKKEEP 50,000, 100,000, 200,000, 400,000 for 10 legs; 800,000 for 24 legs (it has to grow there). Read: the last 5 legs, means of: skills held by a creature (aHeld), their summed grade (aLev), length (aLen), different asks done by somebody (aDone), asks newly mastered a leg (aMast differences).
800,000 counts only if its circuits have been cut at least once before the legs that are read; if not, the four smaller sizes decide and it is reported beside.
**Read as** the slope of log(quantity) on log(size), least squares, each universe by itself.
- Held AND summed grade both with slope 0.8 or more in both universes: what an organism can be grows with the room in nearly equal measure. The claim may say "as complex as its memory allows, and no more", and a bigger device keeps its bigger organisms.
- Either slope under 0.5 in either universe: the ceiling is the world's and not the machine's. The claim says complexity is bounded, full stop, and sizes above 400,000 are taken out of the engine (they cost memory and buy little).
- Between: the slopes are written down, no change.
**Beside, decides nothing here:** slope of asks newly mastered a leg (does the finding of new things need room at all?); mean grade of a held skill by size (does room make skills HARDER, or only more?).

## Read 09:04 UTC, all 128 legs in (read.py)
Slopes, u0 / collective: held 1.128 / 1.134, summed grade 1.146 / 1.175: **first line met in both.** 800,000 counts (first cut at legs 15 and 14). Beside: length 1.077 / 1.092; newly mastered a leg 0.063 / 0.018; mean grade of a held skill 15.5 to 16.3 / 14.9 to 16.5 over sixteen times the room.
