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

## Amendment 1 (after fA1, before any K run finished; no K data seen): F is unsound here, rule on per-universe sums
fA1's final self-check (`incrCheck`, "should be 0") reported 5,990,624 of 26,000,000 checked records MISSING from the union. Cause
(read in the engine): #503's lifetime record is cut at every second rotation of the bounded set (`seen5Rotate` shifts `oLogK` down by
`oLogCut`), and `field-rate.js` resets its read position only when the record's total falls below it, so a rig lagging a busy universe
loses the unread entries for good. It undercounts the arm that finds more. The same check shows it in earlier #long guard runs (#625e:
up to 2,960,094 of 3,000,000; #626e: up to 1,977,952 of 2,000,000), so those guards were read off a biased union (biased against the
treatment). The per-universe counts (`S` = sum of n - boot over universes, each universe's own new functions) never pass through the record.
**Amended rule (same thresholds, measures replaced):** (1) count = S at the final sample, every fresh pair K/A > 1.00, geometric mean >= 1.10;
(2) depth = summed uncapped grade of new functions, sum over universes of slot[12].zSum (1-in-8 sample, #603), every fresh pair >= 0.95,
geometric mean >= 1.00; (3) #long guard on S: (lK1 + lK2) / (lA1 + lA2) >= 0.95; (4) opening guard unchanged. F and D.ge17 are reported
beside them and decide nothing. fA1 stands (its S and zSum are sound).

## RESULT (after fK3): DEFAULTS STAY, the opening guard failed
| pair | S K/A | zSum K/A | F K/A (report only) | inputs held A, K |
|---|---|---|---|---|
| F1 | 1.703 | 2.509 | 1.478 | 175, 166 |
| F2 | 1.742 | 2.566 | 1.510 | 175, 166 |
| F3 | 1.718 | 2.580 | 1.555 | 175, 164 |
(1) count: every pair > 1.00, geo 1.721 >= 1.10: PASS. (2) depth: every pair >= 0.95, geo 2.552: PASS. (4) opening: summed inputs
K 496 / A 525 = 0.945 < 0.97: FAIL. Same host for every pair (v2771). K ran 0.78x the ticks (43k against 54k a universe-sum).
Because (4) failed on the three completed fresh pairs, no outcome of the two phone pairs (Q1, Q2) can change the verdict, so they were
not run (CLAUDE.md: do not run what cannot change the decision). `TASK_OPENKEEP` stays at 0, DORMANT, with a named follow-up (#630).
**Where the guard bit:** the first opening (5 -> 6) is level in every pair (18 of 27 at six by 720 s in both arms); the lag is the
SECOND opening: at 1,200 s every A run held 14 universes at six and 13 at seven, K runs 23/4, 23/4 and 25/2. ~~The opening rule counts ALL payments in its window; kept registers keep re-earning on functions of the old
inputs, which dilutes the share that depends on every input.~~ FALSE: in all six runs every universe past tick 2,000 held seven inputs
and every one before it held six, in both arms. The guard read tick speed (K 0.78x the ticks). Verdict unchanged. Per this mechanism's own rule it is not re-registered on another measure.
(The new-only opening rule proposed here for #630 changed no K decision in node and was removed.)
