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
