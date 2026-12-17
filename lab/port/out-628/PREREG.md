# #628: TASK_OPENKEEP 1 (working memory survives an opening) — decision set, registered before any field run
**Finding** (`out-627/fate8-*`, `probe-fate.js`, 8-input node worlds on the shipped engine): 17-37% of all outputs are DIRTY in the
windows after each input opens, 0 at 12 inputs. Cause: `oEpoch` keeps registers through every epoch (#484) except the one that opens an
input, where it converts to raw rows, widens, redraws and junks every input-dependent register bit. **Mechanism:** in the canonical store
(#518) a bit's index is its input assignment and the new input is the top bit, so widening by duplication is exact: `oOpenKeep` widens
every word (registers, published words, ground), redraws rows, rebuilds the canonical inputs, keeps the registers. Default-0 knob is
byte-identical (d3c82224 / 09aad8e7 / 1cd4ca31). **Node** (`out-627/fate8k-*`, 5,000 ticks): dirty 0 in every window; new functions
1.39x and 2.73x on 1.25x and 1.65x the wall time (1.12x, 1.65x per hour); outputs a creature-tick 36-38 against 23-25.
**Where it can act:** only in epochs that open an input. A mature 12-input field never opens, so the knob never fires there and mature
restarts are not run. The test is fresh fields (a default field opens 5 -> 12 over hours) and the phone world (5 -> 8).
Engines frozen in scratch e628: A = engine.html with the knob (default 0, = shipped 3b26e56399b5 world); K = the same with default 1.
Within-host PAIRS, back to back, alone (a pair split by a host change is discarded and rerun). Fresh default fields (bare link, no hash),
1,200 s, whole-run union F and D.ge17 at the final sample: F1 = fA1 then fK1, F2 = fK2 then fA2, F3 = fA3 then fK3. Fresh #long fields,
1,200 s, whole-run F: Q1 = lA1 then lK1, Q2 = lK2 then lA2.
SHIP TASK_OPENKEEP 1 only if ALL of:
 (1) COUNT, primary: every fresh pair's F ratio K/A > 1.00 and their geometric mean >= 1.10;
 (2) DEPTH, co-primary, not worse: every fresh pair's D.ge17 ratio >= 0.95 and their geometric mean >= 1.00;
 (3) PHONE guard: #long (lK1 + lK2) / (lA1 + lA2) >= 0.95;
 (4) OPENING guard (#475): summed over the three fresh pairs, inputs held at the final sample (sum of OPEN.n over universes) K >= 0.97 A.
Otherwise defaults stay; no re-registration of this mechanism on another measure.
