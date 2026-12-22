# #577 — THE SHUFFLE CONTROL OVER CHAINED LEGS, from #576's end state (registered before the first run)
Asked by the engine session after #637 (one 1,200 s pair from #601's state: shuffled 0.251 of shipped over its last 10 minutes).
Question: over hours, does the shuffled field's share stay near 0.25, fall further (selection maintaining what it built), or recover
(generation without selection)?

- **State.** Copies of #576's end state (`/home/user/night16/profile-fn1`: a fresh default field, 27 universes, after 20 legs on #626's
  engine, so a state evolved under the shipped world). One copy per arm, each arm reloading its own copy leg after leg.
- **Arms.** A = main as shipped (engine `05b95a23f73b`, worker `3290390fbcf4`, `311a43b6`+`#637`). B = the same field with
  `#arms=TASK_SHUFFLE:1` (every payment to a random living creature; checked on in 27 of 27 from the sample's `arms`).
- **Legs.** 1,320 s each (#576's legs; a 1,500 s leg of a mature field does not fit the 30-minute job), EVERY 60, UNION=bits, no chain
  (F is not read: #629, #634). Order A1 B1 B2 A2 A3 B3, alone, one at a time. Host logged per leg (`lscpu`, kernel, ticks a minute).
- **Measure.** Per leg, S = the leg's new functions (sum over universes of n - boot at the last sample). Ticks counted within the leg.
  Also, for comparison with #637, S over the leg's last 10 minutes.
- **Reading (the claim, not the engine).** B/A of S in the LAST leg (leg 3 of each arm): **<= 0.5 selected at that horizon; >= 0.8 not;
  between, cannot say.** The trajectory B/A over legs 1-3 answers the question's three shapes: falling (selection maintaining what it
  built), flat near 0.25, or rising toward 1 (generation without selection).
- **Host.** If a container restart moves the host between A3 and B3 (or any matched pair of legs), the last-leg comparison is read per tick
  as well, and said so. If a restart cuts a leg, that leg is rerun from the autosave and the cut one is logged.
- **Decision.** Nothing in the engine changes either way. A reading of >= 0.8 means novelty at the ceiling is not selection-driven over
  hours, which the page must then say and the engine session's next design must target. A reading of <= 0.5 extends #637 to about 75
  minutes of each arm.

## Result
Leg B/A (count / per tick / last 10 minutes): 1: 0.810 / 0.806 / 0.761; 2: 0.591 / 0.444 / 0.554; **3: 0.398 / 0.250 / 0.341 -> SELECTED at
this horizon.** Shipped per tick 26.7k, 26.5k, 26.8k; shuffled 21.5k, 11.8k, 6.7k: the falling shape. B3 crashed at t=180 (renderer 8.1 GB)
and was rerun from the autosave, as registered. Written up as #577 in OEE-NOTES.md.
