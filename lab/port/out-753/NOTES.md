# #753: THE PAGE'S MEMORY CLIMBS WITH THE AGE OF THE CIRCUITS (30 Dec 2026)
The measuring session's day field (#751's engine, from founders): lowest reading after minute 4 of each leg 1,394 1,641 1,842 1,934 2,131 2,288 2,316 2,657 MB over legs 1-8, peaks 2,108 to 4,268.
- **What is LIVE hardly grows.** Forced collection in two fields' pages (`out-744m/memparts.js`), one from founders after four legs, one from a field a day older: array buffers 1.2-1.5 GB in both, JavaScript's own heap 200 against 315 MB, the whole page 1.4-1.9 GB.
- So the climb is garbage waiting to be collected, and how much may wait goes with the size of the live JavaScript heap (a heap is collected when it has grown by a multiple of what the last collection left).
- `holds.js` (one universe, circuits of 715,000 instructions, under node): JavaScript heap 213 MB. The three indexes of the asks are 58 of it and 34 more in typed tables; the living's lists of blocks 70 (35 in a page, where a reference is four bytes).
- `lean.py`: one index for three. The same saves byte for byte in two worlds over two reloads, the same speed; heap 213 to 155 MB, buffers 362 to 328, the process 920 to 771.
