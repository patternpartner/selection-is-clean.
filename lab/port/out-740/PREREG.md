# #740: a reload without the gigabyte. Written 28 Dec 2026, 04:04 UTC, before the page runs
A phone universe with grown circuits needed 1,326 MB for seconds at a reload and kept the pages (1,480 MB after 240 ticks, under node). `askOpen` unpacked all 1,500 circuits, a quarter of a million instructions each, before any was folded into shared blocks. `lazy.py` opens them one at a time, each from the one before it in the save: 452 MB at the reload, 782 after 240 ticks.
**The world is the same** (done before this): state digests equal at every load and save of two legs with a reload between (`state.js`, F24's B u1 as a v 4 save), 40 ticks of the whole engine equal, and equal again on three damaged saves (a changed digit, a wrong region count, a wrong checksum). A save with one row that cannot be read:
today's engine unpacks the table again for every creature and did not come back in sixteen minutes (stopped by me); the new one goes on in seconds with the circuits that came before the bad row, and new lists.
**Runs.** `run40.sh` 1 and 2, cores swapped: A today's engine (74a219461dc3), B `xZ.html`, both from copies of one phone field saved in today's format, six minutes. The number is the page's highest memory (the kernel's mark).
**Rule.** It ships if B's peak is under A's in both and all acceptance rigs pass. If not under in both, it does not ship as a memory fix and I look for where the page's memory is instead. A save of the older format (v 3) is unpacked as before, once.

**04:30 UTC, before any page run.** B is now `xH.html` (sha1 a2ec324f9d15): xZ and `head.py` (#741), which changes only the angle at which an organism's seeds are drawn. What ships is what is measured. `index.html` and `sim.worker.js` (the status line says what an organism does) are the same for both arms.

## The reading (28 Dec, 04:55 UTC): ahead in both, by much less than node said
| | A peak, MB | B peak | after 3 minutes, A | B |
|---|---|---|---|---|
| 1 | 2,425 | 2,222 | 1,973 | 1,820 |
| 2 | 2,380 | 2,335 | 1,935 | 1,830 |

B is under A in both, so by the rule it ships if the rigs pass. But the gain is 45 and 203 MB at the peak and 105-153 after, where one universe alone under node had saved 870. This field is five legs old and a browser's workers give freed pages back sooner than the node run did. **What it is worth is a tenth of the page at most today.** It grows with the circuits, since what is unpacked at once is every circuit at its full length; that has not been measured.
**And a check of mine that checked nothing:** I first compared digests with `node digest.js engine.html`. The rig takes its engine from `INDEX=`, so both lines were today's engine and of course agreed. Run again properly: default 83baa087, 12 inputs 03137c5f, 8 inputs f5092ac7 (seed 11) and 7657d808 (seed 5), with the circuits' own counters equal too; and an engine with one circuit knob changed gives other counters, so the line can fail.
