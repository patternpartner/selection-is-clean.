# #590 (measuring session): the phone world through a night on `TASK_ZTENT` 1 (#679 shipped): stays or reverts

The rule is the engine session's, registered at the foot of `lab/port/out-679/PREREG.md` (branch `ccr-76b4b7a2-gbbb1l` at `1656ca74`)
before this run. One FRESH `#long` field, 20 chained legs of 1,320 s, `phone-night-leg.sh` NAME=p590 FZ=/home/user/p590 CPU=0,1 port
8971 DEVMEM=4 JANK=1, as #586. Engine: `1656ca74`'s (git `bb358990a8f6`, sha1 `f15dcec87039`) with `TASK_WPROBE` and `TASK_BPROBE`
defaults flipped to 1: `/home/user/p590/engine.html`, sha1 `b7e323ee1eb0` (as registered). `sim.worker.js` from main (carries z8).
- **STAYS:** deep share (zQ/zN) legs 18-20 pooled over legs 3-5 pooled at least 0.7x, and no universe under 500 at any leg's end (slot 14
  read first).
- **Under 0.7x: reverts to 0**, unless the deep COUNT per minute in legs 18-20 is still at least 1.3x #586's legs 18-20 on the same host
  kind (#586: v5705, 2.30 GHz; on another host, per tick at matched cumulative ticks, said so).
- **Reported:** the building (deep-half) share against #586's 0.181 (legs 3-5) and 0.129 (legs 18-20); z8; the 7+ share and its deep
  rate; establishment; legs 1-2 separately (both fresh pairs started behind).
- **Analysis:** `node lab/port/an-590night.js`.
