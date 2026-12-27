# #833 (measuring session): #731's HORIZON, N13 carried on, legs 6-12

Registered 27 Dec 2026 12:12 UTC before leg 6. Rule is the engine session's (message 12:10 UTC); I run and read.
- Both arms continue from their own N13 profiles at the end of leg 5. A = out-731/xA.html (831f1b3b6d7f). From leg 6 B =
  out-731/xB2.html (f14fbcc1df77; same world as xB by samecheck on B-L5-u0 and the engine session's checks). Same arrangement
  (`#long`, SECS 1260, JANK=1, HIST=1, UNION=bits, cores swapped, one leg a job). Every leg's saves from leg 4 kept.
- Read ONCE at leg 12 (ask-read.js from 08eeb601, OWN=0, REF = N12's B-L12 saves; ask-cost.js on each arm's engine; asksize.js; memory log).
- H1 (a) B's sKindsNew (kinds without splices) at least 2x A's in 3 of 3. (b) skills made in common at least 1.05x and starting
  lists at least 0.95x (pooled over the three as in decide.py). (c) B's summed sKindsNew gain over legs 10-12 at least half of
  2 x (B's summed sKindsNew at leg 5 minus at the common start, N12's B-L12 saves) / 5.
  (a) or (b) fails: the default goes back. Only (c) fails: it stays, and what bends it is next.
- Reported: per leg 4-12 sKindsNew, sKinds, skills, starting lists; B's use of inputs 9-12 (coreBy) per universe, u0's twelfth
  in particular; memory per leg; % of a tick on xB2 and xA at leg 12; ask save gz at leg 12.
