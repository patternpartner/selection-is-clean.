# #828 (measuring session): #727's HORIZON. N10 carried on, legs 6-15

Registered 26 Dec 2026 ~21:15 UTC before leg 6. Design and decisions are the engine session's (message 21:03 UTC); I run and read.
#826 is DROPPED (engine session: #726's horizon no longer describes a world anybody runs); N9 stopped mid-leg 11, unread.

- Both arms continue from their own N10 profiles at the end of leg 5. Same arrangement: `#long`, SECS 1260, JANK=1, UNION=bits,
  PORT 8971 under own-net.py, cores swapped per leg, one leg a harness job. New: HIST=1 (history rows at the last sample) and
  renderer memory per arm logged 1,200 s into each leg (`mem.txt`).
- A = out-727/x-A.html (9fe65e8cc5d5). B = out-727/x-C.html (781ce2a6960d, the shipped engine; circuits as chains of shared
  blocks, bit-identical to x-B by the engine session's samecheck.js on two F17 saves; it opens x-B's saves).
- Read ONCE, at leg 15, every leg's saves kept until then where disk allows: held, list-free things, structured grade per leg for
  both arms; for B where it stops or bends, and what is full then: room.js places a region against 8,192; circuit length against
  32,000; % of a tick (lab/port/ask-cost.js); ask KB gzipped; renderer memory B against A. Also the law column for B u1.

Decisions (engine session's):
- B bends when a list or the circuit length is full: #728 (lifting both) follows, starting from this field's save.
- B bends with room left everywhere: the limit is elsewhere; the engine session stops building room and looks for it.
- Page more than 1 GB over A, or B over 5% of a tick: pace is cut.
- B under 1.25x A on any of held less chance / list-free things / structured grade by leg 15: #727 is reopened.
