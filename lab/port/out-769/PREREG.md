# #769 (written 30 Dec 2026, 20:02 UTC, before any field run): a circuit forgets its beginning
**Why.** A circuit only ever grows: 500,000 to 950,000 instructions after some hours, 2.1 million asks at about ten, and a field's page 7.4 GB at its eleventh (G, leg 32). No phone holds that, and no machine holds it for a week.
**What (`forget.py`, `TASK_ASKKEEP`, 400,000).** When the longest circuit of a universe has more than that many instructions every circuit drops its first blocks, as many pieces for all so that relatives still read alike, down to about 0.8 of it, and starts from the sixteen words it held there. Everything built since stays exactly as it was. Skills only the first part showed are given up; asks nobody meets any more leave the list and are remembered as known (two generations of a million keys), so none is asked for again as new.
**Design, circuits alone, u1 of F31's arm B, six legs of 1,530 ticks, one seed** (`gain.py`: mastered since the start, whoever lists it still):
| | mastered since | grade | instructions | skills held | ms a tick |
|---|---|---|---|---|---|
| keeps all | 251,008 | 16.8 | 950,000 | 208,000 | 100-132 |
| 600,000 | 260,301 | 16.7 | 400-500,000 | 79-102,000 | 85-97 |
| 300,000 | 243,831 | 17.1 | 180-208,000 | 33-40,000 | 61-82 |
So the pace of invention does not rest on what was built long ago. 400,000 is between the two and has not been run.
**What it gives up, said first:** skills a creature holds stop growing (they level where the window is full) and with them any count of what is made in common at one moment. Growth without end was never going to fit; this chooses going on over getting longer.
**Decision: two pairs of fields**, F33 from F31's arm B, F34 from F32's arm B; A is the shipped engine (#768), B the same with forgetting; three legs of 21 minutes, both arms at once, cores swapped each leg, nothing beside them (#767 waits between its legs). Only universes in which B forgot (`aCut` 1 or more in a reading) count, at least four of the six; fewer: inconclusive, one more leg each.
**Ships if** (counted universes pooled, sums B over A)
1. newly mastered since the start at least 0.90, no universe under 0.70;
2. kinds made in common at the end and not at the start (`ask-kinds.js KEYS`) at least 0.90, which counts against B, since B forgets some of its own new ones;
3. mean pay-grade of the newly mastered at least 0.95;
4. the page's highest and its floor in leg 3 lower than A's in both pairs;
5. word ticks at least 0.95;
6. nothing thrown, all universes back at every load, none under 1,000 alive at a leg's end unless A's is too, and lines of descent (`kBig`) at least 0.7 of A's.
**1 or 3 fails**: forgetting costs invention in a field: a longer window (800,000) is a new experiment. **2 alone fails**: read whether by the forgotten; no ship. **4 fails**: there is no reason for it; closed. **5 fails**: timed under node first. **6 fails**: a fault; found before anything else.
**Seen before the first field run** (added 20:28 UTC): of the design's kinds of skill made in common after six legs and not at the start, 299,629 with 600,000 instructions against 288,244 keeping all (1.04x); 934 were found by both, though both runs began from one saved world. xB: digests 83baa087 and f5092ac7 unchanged; a save made after forgetting and read in a fresh process gives the same skills, lists and random state (`fat.js`, two universes); page-check from F31's profile: all three forgot, threw 0. Two faults were found on the way, both by checks of ours: start words named before the constants of a long word's key were in place (the save's checksum caught it), and a class used before it was defined.
