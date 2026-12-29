# #745b in the field: two parents by merging, and more asked for. Registered 29 Dec 2026, before any field run

**Question.** In the circuits' own simulation, over five legs with a reload after each, organisms gained 1.75x and 1.68x the new kinds, 1.78x the skills held. Does a running field?
**Arms.** A `xA.html` = main (sha1 cc73346ad6d6). B `xB.html` (3487447fd5b7) = A with `out-746/garbage.py` (the same world, less thrown away) and `out-745/merge.py`: `TASK_ASKMERGE` .5, `TASK_ASKTRIES` 1,600 (was a fixed 400), `TASK_ASKOPEN` 4,096 (1,024), `TASK_ASKNEARK` 3 (8). `TASK_ASKMERGE=0 TASK_ASKTRIES=400 TASK_ASKOPEN=1024 TASK_ASKNEARK=8` in B is A's world bit for bit. The world of words is the same in both (digests).
**Runs.** Pair F25 (engine session) from F24's B at leg 5; pair N17 (measuring session) from its own long field. Five legs of 1,260 s, side by side, `#long`, cores swapped each leg. One reading, after leg 5, `ask-kinds.js` whole (no sampling) in A's engine for both, `ask-cost.js` in each arm's own.
**Lines: what was GAINED since the common start, summed over a pair's three universes, B over A; pooled over the two pairs.**
1. kindsNew at least 1.25 and above 1 in at least 5 of 6 universes; strict at least 1.2.
2. Grade of the new kinds as a share of noise (`sum`) at least 1.2: more, and not easier ones instead.
3. Skills held and functions made in common: each at least 1.1.
4. Skills held of the starting lists, a level: at least 0.97.
5. Cost: circuits at most 13% of a tick in every universe of B; B's words ticks at least 0.92 of A's over the five legs; asks of a save under 7 MB gzipped; B's highest memory (the kernel's mark, leg 5) at most 400 MB over A's.
6. Alive: no universe of B under 1,000 creatures at the reading unless A's is too; variety at least 100 effective circuits a region on average.
**Forecast** 1.70, 1.67, 1.6, 1.75, 1.00.
**Rule.** All hold: SHIP. Only 5 fails: held, the cost worked on, the page or cost run again. 1, 2, 3, 4 or 6 fails: merging and wider asking are NOT shipped; the garbage fix ships alone after its page set. kindsNew under 1.0 on the first pair ends the set.
**After**: shipped, the horizon goes to leg 12 on N17, and MODES' complexity is read on it. Not shipped: `#744`'s width arm is finished instead.

## Amended 29 Dec 2026, 05:23 UTC, during leg 1, before any reading (the measuring session's attacks)
- **Speed must not pass for finding.** The garbage fix is in B alone, so B's ticks may come cheaper. When B's words ticks over the five legs are more than A's, the ratios of lines 1-3 are divided by the ratio of ticks before they are ruled on (`decide.py` prints both). The arms stay as they are: leg 1 was running.
- **Line 3 is ruled on `common` alone** (made in common whatever any list asks). `held` counts against each arm's own lists, and B's are four times as open; it is reported.
- **Lines 1 and 2 credit merging and wider asking together**, not either. In simulation (540 ticks): asking alone 1.39x, merging alone 1.54x, both 2.19x new kinds. How often a merge is made, there: tried on 14,279 of some 28,000 copies; 2,298 too far apart, 3,326 with nothing new, 8,655 made, 8.6 instructions brought each.
- **Line 5, size**: under 7 MB in F25; in N17, which starts at 5.7 MB and more, at most 1.4 times A's.

## F25 and N17 are void, 29 Dec 2026; second registration, 08:06 UTC, before F26 starts
**What went wrong.** xB counted its merges in `globalThis.__askMg` and read it back by its bare name. Under node that is one thing; in a page a universe's globalThis is an object of its own and the name is not defined, so EVERY merge threw, the engine swallowed it (as it does what a birth throws), and the newborn was left without a circuit of its own. In both sessions' fields about 1,000 of 1,650 creatures came to share one circuit. All my checks were under node. The field ran five legs on each machine for nothing.
F25 was read in part (six of nine saves) before the fault was looked for: B held 5,640 to 25,358 skills where it had begun with 32,394 to 62,312. That says nothing about merging. No reading of a working B in a field exists.
**Mended**: xC.html (sha1 5b23e477365e200842f818680e9d71766e679381): the counter has a name of its own, nothing else differs (five lines). **New gate**: `lab/port/page-check.js` runs an engine in a page from a grown field and reports everything thrown and how many circuits are left; xB fails it within two minutes, xC passes.
**The rule, the lines and the amendments above stand as they are**, with xC for xB, F26 for F25 and N18 for N17; both arms are run again from the same start. One reading after leg 5.

## Ruling on F26, 29 Dec 10:54 UTC: NOT SHIPPED (lines 1, 2 and 5 fail)
Gained since the start, B over A, pooled over three universes: kinds not splices 1.186 (1.25 asked; up in 3 of 3), strict 1.154 (1.2), grade 0.930 (1.2), made in common 1.236 (1.1: holds), held 1.265, starting lists 1.000 (holds). B's word ticks 0.736 of A's (0.92 asked). Circuits 6.7-11.0% of a tick, saves 2.6-4.9 MB gz, highest memory 2,678 against 2,672 MB, variety 312-416, no collapse, nothing thrown.
**Why B was slow is not the merging.** Whole engine, one save, 150 ticks, twice: xA 403 and 386 ms a tick; garbage.py alone 536 and 512; merge.py alone 394 and 384. The rebuild that moves fourteen columns of five types through one loop is what cost the third. It was checked for sameness, never for speed, and it won nothing it was made for: the pages' peaks are level. Out.
This build cannot ship, whatever N18 reads. Merging without it is a new arm and a new registration.
