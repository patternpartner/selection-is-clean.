# #655 PREREG: PUB only at the 12-input ceiling (TASK_PUBN 11), fresh desktop fields, structured novelty

Committed before the first decision run.

Question: does a fresh default field find more structured new functions if PUB (#639, publish only the new) acts only once a
universe holds 12 inputs (TASK_PUBN 11), and below that every output is shown as in the phone world (#652)?
Node (DESIGN.md): PUB 0 gave 7.3-15.2x the structured new functions in 5,000 ticks on 3 of 3 seeds, count 0.29-0.48x.

Arms: A = the shipped engine (`x-A.html`, a copy of engine.html with TASK_PUBN 0); B = the same with default TASK_PUBN 11 (`x-B.html`).
Fresh default fields (no hash, default 27-universe field), `field-rate.js` SECS 1200, EVERY 60, UNION=bits, alone on the machine,
one host for the set (host logged per run). Order A1 B1 B2 A2 A3 B3. Read last sample minus first (`fanalyse.js`).

Rule:
- Primary: structured new functions (slot ev zLo summed over universes) B/A >= 1.5 in 3 of 3 pairs.
- Guard (opening, #475): mean inputs held over universes at the last sample, B/A >= 0.90 in 3 of 3 pairs.
- Count S and ticks K reported, not ruled (the count is the contaminated ruler, #650).
- Both hold: SHIP TASK_PUBN 11 as the default (phone world unaffected: its ceiling is 8 and its PUB is already 0). The long horizon
  (12 inputs, hours) then goes to the measuring session as a night pair.
- Otherwise: no change.
- A run that crashes or reads fewer than 20 universes is re-run once; a container restart that changes host mid-set restarts the set
  as within-host pairs (#622).

## RESULT

| pair | structured (zLo) B/A | count B/A | ticks B/A | inputs held B/A | structured share A / B |
|---|---|---|---|---|---|
| 1 | 3.39 | 0.528 | 1.276 | 1.068 | 0.045 / 0.290 |
| 2 | 3.58 | 0.535 | 1.338 | 1.094 | 0.038 / 0.257 |
| 3 | 1.51 | 0.415 | 1.210 | 1.037 | 0.057 / 0.208 |

Primary 3 of 3 (pair 3 by 0.01), guard 3 of 3: SHIP. One host for all six (Xeon 2.10GHz, 4 cores). Default TASK_PUBN 11;
TASK_PUBN=0 restores (engine 9af50f3003bc). New engine a85a1ba19ecf; TASKS digest d3c82224 (was 33b7d79c), 12-input 2d79dabd and
8-input 1cd4ca31 unchanged. This is a 20-minute verdict and #583 has already shown the phone world's structure decaying within an
hour under PUB 0: the horizon goes to the measuring session's #582 night on this engine.
