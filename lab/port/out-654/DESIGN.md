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

## RESULT, first screen (node, 4,000 ticks, all at the 8-input ceiling)

| arm | zLo vs base s11 / s12 / s13 | count vs base | structured share (base 0.66 / 0.64 / 0.57) |
|---|---|---|---|
| TASK_LOOP=0 | 0.027 / 0.049 / 0.033 | 0.117 / 0.115 / 0.074 | 0.15 / 0.27 / 0.25 |
| TASK_STEPX=4 TASK_PAYS=1023 | 0.482 / 0.499 / 0.524 | 0.688 / 0.559 / 0.448 | 0.46 / 0.57 / 0.67 |
| TASK_LOOPRD=0 | 0.771 / 0.241 / 1.140 | 0.662 / 0.202 / 0.819 | 0.77 / 0.76 / 0.80 |

By the table above: LOOP and the step/payment lift CARRY structure (<= 0.67x off, 3 of 3): no set, recorded.
LOOPRD is mixed on zLo: nothing to test. LOOPRD's own share of structure is the one consistent sign (off is MORE
structured on 3 of 3, 0.76-0.80 against 0.57-0.66): the sector turn adds unstructured functions on top.

## RESULT, second screen

| arm | zLo vs base s11 / s12 / s13 | count vs base | structured share (base 0.66 / 0.64 / 0.57) |
|---|---|---|---|
| TASK_RBFULL=0 | 0.516 / 0.614 / 0.544 | 0.565 / 0.579 / 0.447 | 0.60 / 0.67 / 0.70 |
| TASK_GROUND=0 | 0.558 / 0.819 / 0.620 | 0.682 / 1.047 / 0.646 | 0.54 / 0.50 / 0.55 |
| TASK_KEEPREG=0 | 0.446 / 1.015 / 0.379 | 0.377 / 0.865 / 0.328 | 0.78 / 0.75 / 0.66 |
| TASK_GNEW=0 | identical world (same digest) on 3 of 3 | | |

Immediate rebuilds carry structure (3 of 3 <= 0.67). The ground and working memory are below base on 2 of 3 and
not above it on the third: no set by the table. Keeping new words in the ground (#457b) is DORMANT in today's world:
it acts only on a creature over its payment allowance, and at 4,095 no creature gets there (node 3 of 3 byte-identical;
#576's night field read gNew 0 in every leg). Kept, because TASK_PAYS=255 TASK_NFL=19 restores a world that needs it.
Working memory, like LOOPRD, raises the UNSTRUCTURED share (off is more structured on 3 of 3).
