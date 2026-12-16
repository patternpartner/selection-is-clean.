# #573 — the phone world (#long) through a night on #623's engine, LOOP on (registered before leg 1)
Requested by the engine session (16 Dec 2026): the long-horizon check LOOP lacks (nothing past 20 minutes measured). Same rig as #571/#572
(`phone-night-leg.sh`, NAME=pn3), engine `7ee1d7c4fe9d` (main 1c6fbc77: #623 TASK_LOOP 1 and #623b's byte-identical
READ cache) pinned in /home/user/pnight3, 20 legs of 1,320 s. Host at leg 1: 6.18.44-fc-v2641, Intel(R) Xeon(R) Processor @ 2.30GHz (#572 ran on v2641 at 2.30 GHz).
- Measure: n - boot per tick at MATCHED CUMULATIVE field ticks (`match-phonenight.js pn3 pn2`): #573's last three legs against #572's
  per-leg rates over the same cumulative-tick window (only over the range both reached; say so if #573 reaches fewer ticks).
- At or above 0.9x #572 -> LOOP stands on the phone. Below 0.9x -> the engine session gates LOOP off at TASK_NMAX<=8.
- If the host differs from #572's (v2641, 2.30 GHz), the matched comparison still applies (it is the design that answers a host change);
  the per-hour figure is reported beside it and is host-confounded.
- Guards reported: memory (3.5 GB), reloads (3 of 3), ev.full.

## Amendment 1 (registered after leg 9, before #573 reached the window; cumulative ticks 175,292)
#573 ticks faster than #572 (18-19k a leg against #572's 8-9k late), so it will pass #572's last cumulative tick (264,631) around leg 14
and its last three legs will lie beyond #572's range: the registered "range both reached" would be empty. So the decision window is
fixed to the late range both nights reach: #572's last three legs, cumulative field ticks 238,606-264,631. #573's rate over that window
is its per-leg rates weighted by each leg's ticks inside it (`match-phonenight.js` with the roles swapped: B = pn2 legs 18-20, A = pn3);
the ratio is #573's rate / #572's 20,462. Same lines: >= 0.9x LOOP stands, < 0.9x gate LOOP off at NMAX<=8.
#573's legs 18-20 (later in life than #572 ever reached) are reported beside it, not used for the decision.
