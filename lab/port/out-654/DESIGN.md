# #654 design (node, not a decision): phone-world mechanisms under PUB 0, read on structured novelty

#652 shipped PUB 0 in the phone world (TASK_NMAX <= 9) on zLo (new functions under half of a coin-flip table's grade).
LOOP (#623), LOOPRD (#625) and STEPX 8 / PAYS 4095 (#626) shipped on the COUNT, under PUB 0 at 8 inputs (phone gates)
and under PUB 2 later. #650 found loops add noise as well as structure. Question: does each still carry zLo in today's
phone world?

Arms (TASK_NMAX 8, 4,000 ticks, seeds 11 12 13): base; TASK_LOOPRD=0; TASK_LOOP=0; TASK_STEPX=4 TASK_PAYS=1023.
Read: zLo, seen (count), zLo/seen.

What each outcome leads to (written before reading):
- An arm with zLo >= 1.5x base on 3 of 3 seeds: that mechanism costs structured novelty in the phone world.
  Register a phone field set (3 pairs, #652's rig, zLo primary, count beside it) to switch it off where TASK_NMAX <= 9.
- Every arm within 1.5x either way, or mixed: nothing to test. The count-shipped mechanisms stand on zLo, so the
  next question is elsewhere (what raises zLo at 12 inputs).
- An arm with zLo <= 0.67x base on 3 of 3: the mechanism carries structure. No set; record it.
Node resolves only severalfold (#397), so the 1.5x bar is a screen, not a ruling.
