# #817 (measuring session): the horizon of #714's regions — pair N4 carried on to leg 12

Registered 25 Dec 2026 ~18:08 UTC, after the engine session's ruling (F10 + N4 pooled: all six lines hold, #714 shipped,
engine hash-object 60ef7b709300 = x-C.html) and BEFORE leg 6 is launched or read. Asked for by the engine session.

Arms: unchanged from #816. A = `x-A.html` (52f8a40f1c3b, the engine before #714), B = `x-C.html` (402fa3bbd4fe, now the
shipped engine). Same profiles (`/home/user/n714c/{A,B}/prof`), same rig (`N4/run.sh LEG`, 1,260 s a leg, two cores each,
swapped each leg, `#long`, PORT 8971), legs 6-12 (7 more legs; leg 12 ends ~4.2 hours of field time). Readers unchanged:
`read.js` (asks-legN.txt, `table.py`) and `read-guard.js` (guard-legN.txt). One pair, one host: no pooling.

Read at leg 12 (B over A, mean of three universes as in `table.py`):
1. HOLDS if different things on equal heads (read.js) is at least 1.5x AND home/away in B is at least 1.5 in 3 of 3 universes.
2. Held a creature: report whether the gap (0.83x at leg 5) CLOSES (leg 12 ratio above 0.88), WIDENS (under 0.78) or holds
   (0.78-0.88). Reported, not a pass line.
3. The engine session's decision trigger, stated here as registered: FALLS if things on equal heads is under 1.2x at leg 12,
   OR B STALLS while A goes on: B's different things (mean of three, read.js) leg 12 / leg 8 under 1.05 with A's ratio above 1.05.
   Either -> the engine session registers a pair on merging or re-dividing regions. Neither and line 1 holds -> regions are done.
   Between (things 1.2-1.5x, no stall): reported as WEAKENED, no new pair from this alone.
List-free things and grade (read-guard.js) are reported beside, not ruled.
A container restart mid-leg: that leg's lines are moved aside as *-legN-cut.* and the leg rerun from the profile (as #808).
