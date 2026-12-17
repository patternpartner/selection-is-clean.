# #576 — a FRESH default field through a night on #626's engine: do the allowances bind? (registered before leg 1)
Requested by the engine session (17 Dec 2026), as #626's write-up asked: "read outputs per creature-tick against both allowances on a night
first", now that TASK_STEPX is 8 and TASK_PAYS 4095. One fresh default field (bare link, 27 universes), alone, engine `ee00cecc01af` (main;
the world of 3b26e56399b5) pinned in /home/user/night16, `field-night-leg.sh` (NAME=fn1), 20+ legs of 1,320 s, reload each leg, port 8962.
Per leg: S = new to each universe since boot, summed (n - boot), and per tick of the leg; ticks per universe; outputs per creature-tick
(ev.outs / sum over universes of mean alive x ticks); paid per creature per epoch (ev.paid / (creature-ticks / 50)); dropped new words over
the allowance as a share of outputs (ev.gNew / ev.outs); OPEN.n; alive (per minute); ev.full; memory; restored per reload; host and ticks
a minute. F is reported (#629's fix is on this engine) but not ruled on.
Decision lines (the engine session's, written before running):
1. PAYS binds: from leg 10 on, paid per creature per epoch >= 80% of 4,095 (3,276), or gNew >= 0.10 of outputs -> the next test is a PAYS
   lift on the night's end state (mature restart; tPN clamps at 65,535). The mean per creature is what the rig can read; said so.
2. STEPX binds: no direct counter. Outputs per creature-tick per leg are reported; if they flatten while paid per creature stays well
   under 80% -> the engine session adds a step-cap-hit counter (counters only) before any lift.
3. Rate: S per tick in the last three legs against the first three legs at the 12-input ceiling (legs where every populated universe
   holds 12). >= 0.9x with neither 1 nor 2 -> no change.
4. Collapse: a universe under 1,000 creatures for a whole leg -> studied (law log, births, income) and reported; no default change.
Across a host change: per tick at matched cumulative ticks (#572's rule); per-hour figures across it are unresolved.
Host at registration: 6.18.44-fc-v2771, Intel(R) Xeon(R) Processor @ 2.10GHz.

## Correction after leg 15 (a measurement fix, the lines unchanged)
Ticks per leg are counted WITHIN each leg (last per-minute sample less the first, x n/(n-1)), not as total ticks less the last leg's.
A reload restores each universe's last save, which in this mature field is 200-500 ticks behind where the previous leg ended (about
9-20 minutes of a universe's time; the rollback #565 also showed from leg 8), so the across-leg count undercounted this load's ticks
2-3x from leg 4 on and inflated every per-tick, per-creature-tick and per-creature-epoch figure by the same factor. My leg reports for
legs 4-15 quoted the inflated figures (e.g. leg 15 "4,576 paid per creature per epoch"; corrected 1,376). S, gNew and full are unaffected.
