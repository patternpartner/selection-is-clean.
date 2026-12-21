# #652: TASK_PUB on the PHONE world, judged on STRUCTURED novelty; registered before any run

**Why (#650, #651):** a size grade is largest for a coin-flip table (#542). Random m-input tables grade (oSz, 300 each) 26 56 114 234 473 951
1,901 3,809 for m = 5..12. In node at 8 inputs (the `#long` ceiling), late 500-tick windows: shipped (TASK_PUB 2) 12.9-15.3M new functions,
1-3% of them under half of noise for their span, mean 0.88-0.90 of noise; TASK_PUB 0 5.2M new, 60-79% under half, mean 0.37-0.46. So PUB
multiplied the count about 2.5x and cut the STRUCTURED count about 15x. The measuring session's #581 phone night reads the same in a field
(new functions at 0.87-0.88 of noise from leg 2). A pay cap at half of noise (TASK_ZNCAP 50, #651) changed nothing: the cause is what a
READ can see, not pay. A coin-flip 256-bit table is new by construction, so on the phone world the count has stopped measuring building.

**The ruler for this set (a change of ruler, declared here, not after):** structured novelty, `zLo` = new functions graded under half of a
coin-flip table of their span (engine counter, sampled 1 in 8 and weighted as zSum is), summed over the field's universes, last sample
minus first. The count S is reported beside it and does not decide.

**Arms:** A = shipped engine (`x-A.html`, TASK_PUB 2). B = the same with TASK_PUB's default 0 (`x-B.html`, the world before #640).
**Runs:** fresh `#long` fields (HASH '#long', DEVMEM=4, taskset -c 0,1, PORT 8962, fresh profile), 1,200 s, EVERY 60, alone, one per
launch, pairs on one host: A1 B1, B2 A2, A3 B3. A pair split by a container restart (uname -r / lscpu change) is rerun.

**Decision (each outcome leads somewhere):**
- zLo B/A >= 2.0 in EACH of the three pairs -> TASK_PUB defaults to 0 where TASK_NMAX <= 9 (the phone world and any world whose pay ceiling
  sits within half of noise), and a mature 12-input set on the same ruler is registered next to decide the rest.
- Otherwise -> no change, recorded; PUB's damage to structure at 8 inputs stays a node and phone-night reading.
Expected from node: B/A about 10 on zLo, about 0.4 on S.
