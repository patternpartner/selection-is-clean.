# #819 (measuring session): #717's pair N5 carried on, legs 6-12
Registered by the engine session 25 Dec 22:29 UTC, written here before leg 6 is launched. A = `x-A.html` (402fa3bbd4fe, main) as before;
B switches to `x-C.html` (fd50e153a082: x-B with the new save format, same world; it opens x-B's saves) from leg 6. Both arms
from their own leg-5 profiles, same rig (`N5/run.sh LEG`). Read at leg 12; legs in between may be read.
(a) STAYS if, at leg 12, things a creature holds >= 1.35x AND different things on equal heads >= 1.2x AND home/away >= 1.5 in 2 of 3.
(b) REVERTED if different things < 1.0x, OR any B universe falls under 500 creatures for a leg where A's does not, OR circuits
    exceed 10% of a gzipped snapshot or 3% of a tick in any universe.
(c) Between: stays, said as a first-hours gain.
Reported per leg: held, held less chance (`chance.js`), things, grade, mean circuit length, the share of creatures within 5% of
the 2,000 cap (length >= 1,900), and each arm's mean generation (part of the gain may be a faster line, not better copying:
F11 leg 5 B 183 generations against A 146; N5 leg 5 B 195 against A 179).
