# #575 — the phone world per REAL HOUR: the shipped #626 world against the #623 world, mature restarts (registered before the first run)
Requested by the engine session after #574 (LOOPRD 1.35x per tick but ~0.78x per real hour on the phone). The user's own field is a phone.
- **Arms.** A = shipped engine `3b26e56399b5` (#626: TASK_LOOPRD 1, TASK_STEPX 8, TASK_PAYS 4095). B = the same file with those three
  defaults set to the #623 world (LOOPRD 0, STEPX 4, PAYS 1023), `/home/user/m629/eB.html`, digest checked against main run with the three
  knobs (8 inputs, SEED 11, 2,500 ticks): eB.html gives 890d4a95, as expected.
- **States.** S3 = #573's end state (evolved under LOOP, no LOOPRD), S4 = #574's (evolved under LOOPRD), frozen in /home/user/m629.
- **Runs.** `phone-restart.sh`: a fresh copy of the state each run, 1,500 s, phone emulation, alone. Order S3: A B B A, then S4: A B B A
  (8 runs), all on one host; a run on another host is repeated on the set's host or the set is void.
- **Measure.** S per real hour: the sum over universes of n - boot at the final sample (new to each universe since its boot), over 1,500 s.
  Not F (the union; #629 found it loses records at lifetime-record cuts, and under JANK=1 it is RCAP-capped anyway).
- **Rule (the engine session's).** Per state, r = mean B / mean A. Geometric mean of r over the two states >= 1.10 -> #long takes the
  #623 world's three values (a phone-only override the engine session builds). Anything else -> no change.
- Reported beside it: ticks per run, ev.full, memory, restored per boot; per tick (S / ticks) for the record.
- Host at registration: 6.18.44-fc-v2771, Intel(R) Xeon(R) Processor @ 2.10GHz.
