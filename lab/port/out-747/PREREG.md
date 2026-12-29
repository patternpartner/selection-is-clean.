# #747: A CHILD OF TWO RELATIVES, AND THREE NEW PIECES A COPY.  Registered 29 Dec 2026, 11:25 UTC, before leg 1

**Arms.** A `out-745/xA.html` (cc73346ad6d6, what ships). B `out-747/xD.html` (cbd062658405) = A + `out-745/merge.py` + `out-747/more.py`; no garbage.py. B's knobs: TASK_ASKMERGE .5, TASK_ASKMGL 256, TASK_ASKTRIES 1600, TASK_ASKOPEN 4096, TASK_ASKNEARK 3, TASK_ASKINSN 3. With them at 0, -, 400, 1024, 8, 1 it is A (circuits and words, bit for bit).
**Why.** #745b's build found 1.19x the new kinds on 0.74x the ticks; the ticks were garbage.py's. A child of two relatives can carry what two found, so more can be tried in each: in simulation (five legs from B-L5, reloads between) three insertions gain 1.56x the new kinds, 1.19x the skills held of merging alone, which gained 1.75x and 1.78x of A. Six and twelve insertions go on raising what is made in common and lower the skills: parts carried along. Hence line 3b.
**Gates passed before the field** (new, after F25 and F26): whole engine from one save, ms a tick, A 416 382 / B 409 391 (u0), A 502 512 / B 512 510 (u1); page-check FIT, threw 0; reload in a fresh process THE SAME twice; digests f5092ac7 and 83baa087 on both.
**Pairs.** F27 here, from F26's arm A at leg 5 (today's world; no design run has started from it). N19 in the measuring session, from its own field as it stands. Five legs of 1,260 s, both arms side by side, cores swapped each leg, machine alone. ONE reading, after leg 5.
**Lines, on what is GAINED since the common start, B over A, all six universes pooled** (if B ran more word ticks than A, ratios are divided by that ratio first):
1. KINDS: new kinds of skill, splices not counted, at least 1.25, up in five of six; strict at least 1.2.
2. GRADE: summed grade as a share of noise at least 1.2.
3. MORE: made in common, asked for or not, at least 1.1. 3b. SKILLS, NOT CARGO: kinds among asked-for skills (sKinds) at least 1.2 and skills held at least 1.1.
4. NOTHING LOST: the starting lists at least 0.97.
5. COST: circuits at most 15% of a tick; B's word ticks at least 0.92 of A's; asks under 7 MB gzipped (or 1.4 times A's where A starts above 5); highest memory at most 400 MB over A's.
6. ALIVE: every universe of B at 1,000 or more unless A's is under; variety a region at least 100 on average.
**What each outcome leads to.** All hold: B ships, and N19's field runs on to leg 12. Only 5 fails: held, the cost is worked on. Any other line fails: not shipped, and merging is closed unless a measured fault in the build explains it. New kinds under 1.0 on the first pair read: the set ends.
**Liveness may be looked at after every leg** (circuits shared by many, ticks thrown in, looks at the lists); nothing in the lines may be.

## Amended 29 Dec 2026, 11:28 UTC, during leg 1, before any reading
- **Line 3b is scored on ONE list for both arms** (the measuring session's attack: `sKinds` and `held` count against each arm's own lists, and B's are four times as open). The list is the union of A's and B's at leg 5, region by region: `uKinds` at least 1.2 and `uHeld` at least 1.1, gained since the start (the start is scored on the same union, so what both arms gain is what each came to do of it). Own-list figures are reported beside it.
- **How the starting lists are read**: `ask-kinds.js` REF= knew saves of version 3 only, and this pair starts from saves of version 4. Lists are now written out by the engine itself (`ask-lists.js`) and read from those files (REFL=, ULIST=). The line is as it was.

## F27, read 29 Dec 2026, 14:07 UTC (one reading, after leg 5; `F27/decide.txt`)
Gained since the start, B over A, pooled (geo) and by universe (collective, u0, u1):
- 1 kinds not splices **2.55** (2.66, 2.44, 2.56), strict 2.50: holds. 2 grade as a share of noise 1.74: holds. 3 made in common 2.38: holds.
- 3b skills, both arms on ONE list: kinds **2.08**, held 2.01: holds (the own-list figures are the same to 0.01, so the longer open lists were not what counted). 4 starting lists 1.00: holds. 6 alive and variety (354-543 a region against 251-500): holds.
- **5 COST FAILS, by two of its four parts**: circuits 11.2 / **17.0** / 14.8% of a tick (15 allowed; A 6.9 / 10.4 / 10.1); memory **+432 MB** (400 allowed). Ticks 0.954 and the asks' save 6.92 MB gz (7 allowed) hold, the last by a hair.
- New kinds that need twelve inputs or fewer 6.7x A's: the first change since #731 that makes more of the narrow ones too.
So on this pair alone: HELD, as registered. The way out is #727's and #735's: the same world, bit for bit, for less; the cost line is then timed again on these saves and on N19's.
The reading took fifty minutes, so the reader's table work went into C (`lab/port/ask-kinds/k.c`): the same line of output, 53 s to 15 s on an old save; F27's last six parts were read with it.
