# #574 — the phone world (#long) through a night on #625's engine (LOOPRD), registered before leg 1
The engine session (16 Dec 2026) named a #long night matched per tick against #573 as "the useful check" for #625 (TASK_LOOPRD 1: a LOOP
program's READ advances its sector by the pass count). It gave no lines; these are the shape of #572/#573's, proposed here and sent to it.
Same rig (`phone-night-leg.sh`, NAME=pn4), engine `3ecd84944728` (main 85a8e730) pinned in /home/user/pnight4, 20 legs of 1,320 s.
Host at leg 1: 6.18.44-fc-v2641, Intel(R) Xeon(R) Processor @ 2.30GHz (#573: v2641, 2.30 GHz).
- Window: #573's last three legs, cumulative field ticks 299,198-343,908. #574's n-boot per tick over that window (its legs weighted by
  ticks inside it, `match-phonenight.js pn3 pn4 20`, ratio inverted) against #573's 24,476 (legs 18-20: 381.0+354.7+358.8M on
  15,676+14,533+14,501 ticks). If #574 does not reach 343,908, over the part it reaches (at least 22,000 ticks of the window), said so.
- At or above 0.9x -> LOOPRD stands on the phone. Below 0.9x -> the engine session decides on gating LOOPRD at NMAX<=8.
- Guards reported: memory (3.5 GB), reloads (3 of 3), ev.full; per real hour beside per tick. A host change makes the per-hour figure
  unresolved, not the per-tick line.
