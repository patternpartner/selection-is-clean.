# #826 (measuring session): #726's HORIZON. N9 carried on, legs 9-16

Registered 26 Dec 2026 before leg 9 started. Design and decision rule are the engine session's (message 18:02 UTC); I run and read.

- Both arms continue from their own N9 profiles and chains at the end of leg 8. Same arrangement as legs 1-8: `#long`, SECS 1260,
  JANK=1, UNION=bits, PORT 8971 under own-net.py, core pairs swapped each leg, one leg a harness job.
- A = out-726/x-A.html (sha1 860a6653f3fe, the world before #726). B = out-726/x-C.html (sha1 9fe65e8cc5d5 = shipped engine,
  git afc3b6fcf6ac). x-C opens x-B's saves; its world is identical to x-B (engine session's pwcheck.js 3 of 3) and it saves
  mastered asks once (`pi`).
- Nothing is read before leg 16 except the asks line run.sh prints each leg, field-fpcheck after each leg (restore check), and
  a look at leg 9's asks line to confirm x-C loaded B's circuits.
- At leg 16, with the same rulers as #825 (read.js, chance.js, grades.js incl. by-inputs table and mean/p90 grade, fixed.js,
  room.js, asksize.js, ask-cost.js). B's own leg 8, 12 and 16 saves are read for its trend.

Decision (engine session's):
- STAYS if structured grade (list-free, under half of noise) B/A >= 1.3 pooled over the three universes AND B's own structured
  grade at leg 16 >= 1.1x its leg 12.
- B/A >= 1.3 but B at 16 < 1.1x its leg 12: stays; the engine session's next design is what limits it.
- B/A < 1.15, or held B/A < 0.85: the engine session reopens the default.
- Otherwise (1.15 <= B/A < 1.3): stays, recorded as fading.
