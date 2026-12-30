# #753: THE PAGE'S MEMORY CLIMBS WITH THE AGE OF THE CIRCUITS (30 Dec 2026)
The measuring session's day field (#751's engine, from founders): lowest reading after minute 4 of each leg 1,394 1,641 1,842 1,934 2,131 2,288 2,316 2,657 MB over legs 1-8, peaks 2,108 to 4,268.
- **What is LIVE hardly grows.** Forced collection in two fields' pages (`out-744m/memparts.js`), one from founders after four legs, one from a field a day older: array buffers 1.2-1.5 GB in both, JavaScript's own heap 200 against 315 MB, the whole page 1.4-1.9 GB.
- So the climb is garbage waiting to be collected, and how much may wait goes with the size of the live JavaScript heap (a heap is collected when it has grown by a multiple of what the last collection left).
- `holds.js` (one universe, circuits of 715,000 instructions, under node): JavaScript heap 213 MB. The three indexes of the asks are 58 of it and 34 more in typed tables; the living's lists of blocks 70 (35 in a page, where a reference is four bytes).
- `lean.py`: one index for three. The same saves byte for byte in two worlds over two reloads, the same speed; heap 213 to 155 MB, buffers 362 to 328, the process 920 to 771.
- **In a page** (`page.sh p1`, one grown profile, 21 minutes, side by side, 0 thrown): mean after minute 4 2,363 to 2,170 MB, highest 2,857 to 2,714, lowest 1,999 to 1,834. Shipped with #752.

# #754: who does what, as differences (`rows.py`, `live.js`)
`live.js` names the engine line behind every typed array still alive after a collection: 167 of 341 MB was one table, a bit a creature an ask, growing with the list. Now relatives share a reference row and each creature keeps the places where it differs (median 24-118 of 160,000 skills).
- 167 MB to 13; a universe's array memory 436 to 278 MB at 718,000 instructions; ms a tick 42.4 for 43.1, 19.0 for 21.3, 29.8 for 30.3, 32.0 for 30.9 (the old four-region world).
- Same saves to the byte: a young and an old world, 27 legs' offspring over four reloads, founders over eight legs and 12,000 ticks, four regions, a list that fills (4,096 places, 1,961 mastered), both digests.
- `rows.py in out check` adds a function that reads every living creature's circuit again and compares it with its row; `rowchk.js` runs it at every look. It found the one fault the first comparisons had missed: founders hold a circuit nobody has evaluated and so the shared empty row, and the update wrote into that. Found because the full-list case was run.
