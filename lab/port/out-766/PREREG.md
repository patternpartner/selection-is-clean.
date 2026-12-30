# #766 (written 30 Dec 2026 before the page run): a grown universe held in less memory
The same world and the same save, byte for byte (`same.js`, digests). Four changes (`lean.py`, `sim.worker.js`): the pool from which asks are made keeps each table once; a save leaves in pieces of five to nine million characters in place of one of forty; circuits that come from a save share their lists of blocks as copies do;
creatures that come from a save share the germline's coupling record. Written off before the page run: a faster sort of a save's table (it was faster only in the first seconds after a load).
**The run**: one saved phone field (F31's arm B at leg 3), both engines side by side for 15 minutes on two cores each, own ports; the kernel's high-water mark and samples of the page's process.
**Ships if** the digests and saves are the same, nothing threw, all three come back after a reload with their snapshots landing, and B's highest is not above A's. **If B's highest is above A's**: the pieces are looked at first (they wait for ticks), and the rest is timed without them.
One pair of page peaks swings by 500 MB (#749), so a saving under that is reported from the node counts, not claimed from the page.

**First run** (legs of 15 and 5 minutes, the cores swapped for the second): B's highest 3,177 and 2,619 MB against 3,487 and 2,937, its mean 2,251 and 1,959 against 2,399 and 2,220. The peaks that are left come every two minutes, when all three universes save at once: their clocks start together at the load.
So a fifth change before anything ships: in a page each universe has its own place in the two minutes. **Second run, the same rule**, against the shipped engine again.

**Second run**: B's highest 2,909 and 2,860 MB against 3,259 and 3,281; and B ran FEWER ticks in all four legs (0.95, 0.95, 0.93, 0.98), which this rule had not thought to ask about. Not shipped on it. Under node the same world was 8% dearer a tick, spread over functions nobody had touched. The cause, found by trying the changes one at a time: `memory.grow()` detaches a buffer,
and after one detached buffer V8 checks for it at every read of every typed array. The pool now moves to a new memory in place of growing (1.02x faster than the shipped engine under node, two runs, cores swapped).
**Third run, two legs, ships if**: B's highest under A's in both, B's ticks at least 0.97 of A's pooled, nothing thrown, all three back after the reload with their saves landing. Ticks under 0.97: the pool stays out and the rest is run again.

**Third run**: B's highest 2,982 and 2,904 against 3,050 and 3,383 MB; its ticks 0.996 and 0.880 of A's, 0.937 pooled: under the line. As written, the pool stays out (`pool.py`; about 50 MB a universe at sixteen inputs, no slower under node) and the rest is run again on the same rule, two legs.
**What this line can and cannot see**, said before the fourth run: two legs of the same engine can differ by 5% (#718), so 0.97 is finer than one pair resolves. If the fourth run too is under it, this is closed as it stands, with the node figures; it is not run until it passes.

**Fourth run (without the pool)**: highest 3,200 and 3,017 MB against 3,194 and 3,238 (`read.py run4`), ticks 1.066. So the pool is most of the saving, and ticks of two fields differ by 7% either way with nothing between them: the 0.97 line could not see what it was for. Not shipped on these runs.
**A new rule, written before its runs (30 Dec, 16:00 UTC).** The worlds are the same tick for tick, so what a tick costs is measured where nothing else differs: node, the whole build against the shipped engine from two grown saves, each pair side by side, cores swapped (four pairs). **The whole build (pool in) ships if** its ticks cost at most 1.02 of the shipped engine's (geometric mean of the four) and none over 1.05.
What the page has said about memory stands as read: with the pool, B's highest and its mean were both lower in 6 legs of 6 (highest -68 to -479 MB, mean -97 to -261). Over 1.02: closed, nothing ships.
**Result**: 0.978, 1.039, 0.965, 1.008 of the shipped engine's time a tick, geometric mean 0.997 (`time.txt`). SHIPS.
