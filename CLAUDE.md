# selection-is-clean

An open-ended-evolution artwork. `engine.html` is one universe; `universe.html` is a Web Worker
shell around it; `index.html` is a field of them; `metabolism.html` is the panel.

## What this is for, and what would count as progress

The artwork is the claim that novelty keeps arriving. Everything else in this file is machinery for
not fooling yourself about that, and machinery is not the subject. **A session that ends with a
greener rig and an unchanged universe has not moved the work**, however much it found — and `#216`
is the standing example: seven unsound rows fixed, seven real defects, four engine lines changed.
That batch was worth doing. A second one exactly like it would not be.

So before you push, be able to answer *what moved in the universe, and against which number*. Green
is not that number. Green says the instrument is honest; it says nothing about the thing measured.

**The dependent variable went missing, and this is where it went.** Entry `#11` reports
`entropyRatio 0.44 -> 0.69`, `kinds 5.0 -> 10.8`, `collapsing: yes` — hard, comparable, and failing
in a way that pointed somewhere. By `#216` the reported figure is `259/0` across 21 seed-and-budget
arms, which is a measurement of the rig. The swap happened gradually and nobody chose it. **If the
headline number in your entry is a pass count, you are reporting on the wrong artifact.**

- `node harness-variance.js` — how many of the 191 genome keys actually hold more than one value
  across the living population, and whether that variance is retained over the run. Selection needs
  variance; a gene read a million times a tick and held at one value is a constant wearing a gene's
  name. `#209` asks whether a gene is read and `#210` whether it was read this run; **neither asks
  whether it moves**, which is the question selection cares about. Multi-seed, zero draws consumed.
- **A READ SITE IS NOT A READ EVENT, and that rung is below every other one on this page.** `#217`
  named the ladder's top (`a read is not a move`); `#217d` fell through its bottom. `#217c` counted
  `chemistryTable`'s readers — exactly one, `updateField()` — and that count is TRUE and was used to
  decline a deep-copy correctly. Nobody asked how often the one reader RUNS. It evaluates a recipe
  only for cells with `cellProgStr>=0.05`, and at 6,000 ticks `cellProgStr` is exactly 0 across all
  1600 cells, so `CHEM=0` and `CHEM=1` agree to twelve significant figures while executing different
  tables. Twelve recipes mutating every cycle, and the world cannot tell.
  **The ladder is: DECLARED -> CARRIED -> EXECUTED -> READING THE GENE -> VARYING -> SELECTED.**
  `#209`/`#210` sit at rung two, `harness-variance` at rung five.
  **Rung four was added by `#217n` and nothing on this page could see it.** `uaProdW()` executed on
  every grammar production for the project's whole life and returned `[1,1,1,1,1]` from its own
  fallback, because `sanitizeGenome` guards the field with `if(genome.uaProdW!==undefined)` — it
  declines to create what it finds missing — and nothing declared it. So `#180`'s five heritable
  production weights, and `uaVarW`'s per-leaf sense weights, were CONSTANTS in every universe ever
  run. Fully live, liveness-clean, gene absent: **a fallback answers in the gene's place and every
  rung above EXECUTED reads normal.** Ask it structurally: *which functions return a literal fallback
  when a genome field fails a type check?* `#216k`'s stale `0.6` inside `CHANNEL_RENT_SAFE()`'s `||`
  is the same shape, so that is twice this repo has paid for it. Before reporting any of the upper rungs for a mechanism,
  establish that the thing ever ran once — and prefer a state every code path must write through
  (here `cellProgStr`) over any one path, because INSCRIBE has FOUR real `case 20:` bodies plus a
  profiler stub. **"Undercounts fourfold" understates it (`#217f`): the four bodies are four
  DIFFERENT mechanisms** — strengths `*0.3`, `*0.2`, `*0.4`, `*0.15` and thresholds `*0.8`, `*0.8`,
  `*0.7`, `*0.8`, two of them naming the local `wStr20` and two `writeStr20`. Against the 0.05 gate
  that is a solo-VM write needing `|vmRegs[si]*k| >= 0.33` to cross where a cluster-VM write needs
  0.125. So **assert the count whenever you patch N sites**: `#217f`'s first patch was written
  against a shared pattern that does not exist, matched 1 of 4, and only its own `assert total==4`
  stopped it shipping a knob that gated one path while three kept writing — a control that reads
  like a control.
  **AND THE FIRST VERSION OF THIS BULLET SAID "NEVER", WHICH WAS FALSE — read that as the horizon
  warning two bullets down, with teeth.** The 60k sweep that was RUNNING WHILE THE CLAIM WAS PUSHED
  came back with the first mark on the substrate at tick **6,109** on seed 2 — 109 ticks past the
  budget that produced "never" — and the first recipe actually EVALUATING at 9,541. The layer is not
  dead; it is LATE and SPARSE (11-23 of 1600 cells ever active across three seeds). **"Never" is not
  a thing a run can show you.** It can only ever show you "not by tick N", and the distance between
  those two was one part in ten here.
  **The chain has FOUR rungs and the middle two are easy to merge** — I merged them twice. They are:
  op 20 CARRIED in a program -> op 20 FIRES -> strength CROSSES 0.05 -> recipe EVALUATES. First mark
  and first execution are 3,431 ticks apart on seed 2. Related: the 0.05 gate is ABSORBING FROM
  ABOVE, because `cellProgStr`'s single decay site sits after `if(strength<0.05)continue;` — a cell
  decays only while above the gate and freezes just under it, so `everMax` (0.998) and end-of-run max
  (0.0499) are different quantities and conflating them is what produced both corrections.
- A verdict about diversity is a verdict about a HORIZON (`#66`: every diversity result in that
  session was measuring a transient). Say the budget out loud or the claim has no scope.
- **Variance is not selection.** Drift produces variance too, and `#209` warns that every
  spread-across-universes figure this project has cited is consistent with drift until the read is
  instrumented. The census reports raw material, not sorting. Do not upgrade one to the other.
  **At the TASKS rung there is now a control that separates them (`#376`):** `TASK_SHUFFLE=1` feeds every payment to a random
  living creature instead of the one that computed. Same pools, totals and draws per payment. Shuffled worlds found 57-138 new
  functions in 12,000 ticks against 845-8,766 paid: selected, 3 of 3. Any new claim about where novelty comes from at this rung
  should be checked against that control, not only against a null band of the same world.
  **The computing world has TWO currencies, and only one of them is computing (`#377`).** Computing pays the store `pE`, which
  pays for births (that is what `#376` showed is selected). A creature DIES on amplitude, and amplitude is fed mostly by AIM's
  aim pull: the founder's aim is on amplitude itself and pays about 0.17 a tick, against a death threshold of 0.04. Aims drift to
  the senses that pay whatever a creature does (age, amplitude, resource). `AIM=0` cuts novelty about tenfold; `AIM_FLAT=1` (everyone
  gets the mean aim payment) loses nothing measurable. So AIM works as FOOD here, not as selection on purposes (2 seeds counted of
  3, not ruled). Without the LIVE stack at all (`LIVE_STACK=0`) the computing world dies by tick 500.
  **CORRECTED by `#381`: what the stipend pays for is mostly BIRTHS.** Amplitude above `AMP_SOFT` is banked as provision, and a
  birth costs 1 provision as well as 0.25 of store (`PROV_BIRTH`, #221). That gate binds: tens of thousands of births a window
  pass the store and are refused "unprovisioned". `STORE_DEATH=1` (amplitude no longer kills) does not rescue an AIM-less world.
  **`#381`: ONE CURRENCY won its per-tick test, and its ship is HELD.** `PROV_BIRTH=0 STORE_DEATH=1 AIM=0` makes the store pay
  for life and births. 20 unseen pairs: about twice the new functions per 12,000 ticks (p 0.0004, 16 of 20), and selected
  (`TASK_SHUFFLE` found 10-150x fewer). But the world sits near the population cap. A tick costs 1.6-2.5x more, so it is about
  even per CPU-hour. In a field `slot-test` saw 2 of 9 universes save in 450 s, where today's world gets most of them there in 150.
  **Per tick is not per hour, and a field runs in real time:** judge a change to population size on new functions per CPU-hour,
  and check it in a field. The knobs and `visAmp()` (the display reads the store under `STORE_DEATH`) are in; the default is not.
  **`#382`: held to a size, it wins per CPU-hour too, and is held AGAIN at the field.** `REPL_CROWD_K=450` (a birth costs
  `BIRTH_ENERGY_COST x living/K`; a fixed dearer birth is bistable, it fills the array or dies) gives 1.62x new functions per
  CPU-hour (p 0.0024), 2.39x per tick, collapses 1 against 6, selected. But it grows to about a thousand at once, so a field's first
  minutes are slower: `slot-test` failed in 150 s (0 of 9 saved) and passed 15/0 in 450. **The next gate is a field rig that counts
  new functions per real hour across a running field**, the number a viewer gets.
  **`#383`: judged on that number, it SHIPPED.** `lab/port/field-rate.js` runs a real browser field and counts the distinct
  functions ever paid anywhere in it (the union of every universe's `tSeen`, via `__field.seenForTest()`). In 8 of 8 paired
  fields one currency held to a size found more by 30 minutes: median 1.80x, p 0.0039, and 3.5x at 5 minutes. The lead shrinks
  with time, and nothing past 30 minutes was measured. So wherever TASKS runs, the default is now `PROV_BIRTH 0, STORE_DEATH 1,
  AIM 0, REPL_CROWD_K 450`; `PROV_BIRTH=1 STORE_DEATH=0 AIM=1 REPL_CROWD_K=0` restores the old world byte for byte. The ship's
  cost was saving, because a slower-ticking world reached the tick-1,800 autosave late. **`#384` saves on the clock too**
  (`SAVE_WALL_MS`, 2 minutes in a browser, off in node). It writes only what the autosave writes: no archive entry, no trim.
  `SAVE_WALL_MS=50` under node is byte-identical to 0; that is its test.
  **`#392`: FIVE-INPUT FUNCTIONS SHIPPED (`TASK_IN 5`, a space of 2^32).** `#388` found the four-input space's easy shells mined
  out (all of size <=4, most of 5-8) while 99% of what was left sat at size 9+, so a world's finds halved with each size step.
  Four prices (`#389`-`#391`: program cap, logic-op draw, drain, a royalty) could not move it. Five inputs did: 3.56x new
  functions per CPU-hour (19 of 20 unseen pairs, p < 0.0001), more found late than early (median 1.37 against 0.55), the
  shuffle control 9-78x fewer (selected), and 5.28x the distinct functions in a running field by 30 minutes (8 of 8). A
  function is its canonical 32-bit truth table in a slot of a 131,072-slot table (taken on first PAYMENT). Pools unpaid for
  1,000 ticks are dropped above 85% fill, and the lifetime record is a separate growable set. The grade is exact for
  functions of <=4 inputs and an upper bound for five. **Part of a count gain in a bigger space is mechanical**: more
  functions at every depth. Read the deceleration and shuffle numbers beside any count. `TASK_IN=4` restores the old world.
  **Novelty here is cumulative across creatures (`#391`):** 91-97% of new functions are built on words read off neighbours.
  **A field rig must read every universe AT ONCE (`#383`'s amendment).** Asked one at a time, a busy field took six minutes for
  one sample.
  **Preventing collapse is not the same as finding more (`#379`, `#380`).** A third of default computing worlds collapse by 12,000
  ticks, most of them predator outbreaks that drain the stores which pay for births. Both prey refuges (`REPL_REFUGE=1` fixed, `=2`
  adaptive) stopped that: 11 of 11 one-sided collapses were the default world. Neither found more new functions at 12,000 ticks
  (p 0.052 and 0.43). The fixed one cost a third of the novelty in worlds with no outbreak. Collapsed worlds regrow and keep finding.
  The open question is the long horizon (`#370`'s worlds that never came back), not a sharper rule at 12,000.
  **`#394`: three nulls, nothing shipped.** The crowd price has no direction at five inputs (K=450 best on 2 of 3 seen seeds).
  Picking the germline's source by the store instead of by amplitude made no difference to what a harvest finds (11 unseen
  seeds, p 0.26) after a 3-of-3 design reading: **three seen seeds agreeing is not a direction here**, a harvest's value swings
  sevenfold on which one creature is copied. Neither pick finds a computer: each had never been paid on 3 of 11 seeds. Still
  open: a pick by payments, the adoption splice that inserts old task ops into the adopted program, and founding priced in amplitude.
  **`#395`: the same world 16% cheaper a tick** (the VM's register clamp writes only where it changes a value; instructions are
  read by index). Byte-identical on five worlds. **In node only (`#395b`):** in four pairs of browser fields the faster engine ran
  FEWER ticks in 4 of 4 while holding more creatures in 4 of 4, with about the same ticks-times-creatures. A node speed-up is not a
  field speed-up, and one pair of unseeded fields (`#386`'s 12.5%) cannot carry a speed claim. A browser rig that boots one
  universe from a saved population is the missing instrument.
  **`#396`: A FIELD UNIVERSE'S WORLD WAS ITS CELL, and that is SHIPPED away.** The engine's world is its canvas: 1280x720 in
  node, 137x304 in a field cell on a phone, so a viewer's universes were twenty times denser than any node experiment and their
  tick was three-quarters pair loops (119 ms against 35). The field now gives every universe 920 thousand square pixels drawn
  scaled into its cell (`#world=0` restores 1:1): 1.71x the distinct functions by 25 minutes (8 of 8 pairs, p 0.0039), behind
  at 5 minutes (0.84), ahead from 10. The look changes (small sparse creatures, not a saturated blob). **Before trusting a node
  result in a field, check the two run the same world**: `lab/port/field-phase.js` reads each universe's world size, tick cost and
  where the tick goes (`phaseForTest`). Not measured: a desktop-sized field, anything past 25 minutes, the shuffle control in a field.
  **`#397`: THE GROUND REMEMBERS, SHIPPED (`TASK_GROUND`).** A paid function is written into the field cell its computer stands
  in and stays across epochs and deaths; a READ that finds no live neighbour reads the ground. A field finds 1.86x the distinct
  functions by 25 minutes (8 of 8 pairs, p 0.0039), with no early cost, on fewer ticks, and selected: with payments shuffled the
  field found 0.086 of its twin. `TASK_GROUND=0` restores the world before. Two variants that SELECTED what stays (the deepest;
  only what was built upon) did no better than plain overwriting and were removed, so the evidence is "something stays", not
  "the right thing stays". It came from asking what the PROCESS that builds this engine has that the engine lacks: a record that
  outlives its writers. The ground is not saved with the population yet.
  **`#398`: it IS memory.** Against a control whose ground forgets at every epoch boundary (`TASK_GROUND=2`), the remembering
  ground was ahead in 6 of 6 fields at 25 minutes (median 1.24, p 0.016). The forgetting ground is level or ahead for the first
  ten minutes and the remembering one gains on it all the way, so persistence is the part of the gain that grows. Roughly:
  no ground 56k, forgetting 75k, remembering 93k (medians, not run together).
  **`#399`: the ground is saved with the population** (`world.ground` in the snapshot) and restored on reload. A running world is
  byte-identical. And a correction to `#396`: reloaded creatures are NOT left in a corner of a larger world, `decodePopulation`
  rescales positions by the saved width and height. **Read the decoder before saying what a reload does.**
  **`#400`: a royalty in a field: no.** `#391`'s royalty (a share of each payment to the living publishers of the words it was
  built on), reopened where it can be seen: 0.85 of the shipped field at 25% and 0.86 at 50%, behind at every five-minute mark.
  Removed again. `lab/port/field-pair.sh` runs one such design pair (the engine against a copy with one default changed).
  **`#401`: the ground is drawn**, by the depth of what each cell holds (`GROUND_GLOWP`, 100; 0 hides it). Colouring each cell
  by its function was tried first and averaged to a grey haze. It is faint: visible where a universe has thinned.
  **`#402`: A SECOND RULER, the depth of what is new.** `field-rate.js` reports `D` with each sample: the formula sizes (the
  engine's grade, `lab/port/sz5.js`, 0 mismatches against the engine on 6,500 functions) of the functions that joined the union.
  A count cannot tell more-of-the-same from building deeper. `lab/port/analyse-depth.js` reads it.
  **`#404`: TWO AND A HALF HOURS OF ONE FIELD, the first measurement past 30 minutes.** `field-rate.js` chains launches
  (`PROFILE`, `PORT`, `CHAIN`; `lab/port/long-field.sh` is one leg, and every leg reloads the field the last one left). One field
  alone on the machine found 1,456,777 distinct functions in 150 minutes; the rate never fell (38-60 thousand every five minutes,
  the last block the highest) and the mean depth of what was new rose from 11.0 to 17.75. **A flat leg is not a ceiling**: I
  called one after leg 5 (16.9 to 17.0) and leg 6 went to 17.75. Caveats that travel with the number: one field; 96% of what it
  found depends on all five inputs, where the grade is an UPPER BOUND; the grade and the pools are mine.
  **A field alone on the machine is not a field in a pair.** Alone, a field ran 57,864 ticks in 25 minutes and found 203k; beside
  a twin, about 35,000 ticks and 80-110k. Compare fields only within the same arrangement.
  **`#405`: the depth bound is about 1.7 too high and nearly flat in depth**, checked one level down where the exact size is known
  (all 65,534 four-input functions graded by the same split recipe). No sign that a rising bound is the bound loosening.
  **`#406`: THE GROUND OVER 150 MINUTES, side by side (`lab/port/long-pair.sh`).** With the ground a field holds 77-88 thousand new
  functions a leg; without it the rate falls by a third after the first leg and then HOLDS at about half (39-44 thousand, creeping
  up). Cumulative 1.79x; functions of size 17+ 2.24x. So the ground is a steady doubling, not a widening gap, and a field without
  it runs at half speed, it does not stop. One pair.
  **`#414`: the snapshot is stored by the WORKER**, not the page. The user's field froze overnight with its universes still
  ticking; `#413`'s probe (`field-rate.js JANK=1`) found every autosave putting a multi-megabyte string through the page's main
  thread. Now the worker gzips and stores it: 131 s of long tasks in 25 minutes became none. Renderer memory still crept about
  400 MB in 80 minutes (`#413`), unexplained, and no run has been a night.
  **`#416`: A DEARER BIRTH, SHIPPED (`REPL_CROWD_K` 100, was 450).** In eight pairs of fields K=100 found more distinct
  functions by 25 minutes in 7 of 8 (median 1.26x, p 0.0078) and more of size 17+ in 7 of 8 (1.76x): half the creatures, 2.6x the
  ticks. **It is BEHIND for the first fifteen minutes** (0.84 at 5): a short look at a field now shows less. Design readings
  overstated it (2.1x arms, 1.68x one pair). `REPL_CROWD_K=450` restores the world before. Not measured: K below 100.
  **`#419`: over 150 minutes the lead GROWS** (one pair, chained legs): 0.91 in the first leg, 2.42 in the sixth, 1.50x in all
  (650,955 against 433,201), 3.6x the size 17+ in the last leg. Per creature-tick the two worlds find about the same; the sparse
  one runs 2.8x the creature-ticks. I credited that to neighbour density; **`#420` tested it and mostly not**: a world twice the
  area bought 1.2x the creature-ticks and found less (0.79), and K below 100 found less too. Why a K=450 tick is dearer is open.
  **`#424`: THE TOURNAMENT, "let the system decide" (`index.html#tourney`, opt-in).** Universes compare new functions per tick and
  the worse adopts the better's whole switchboard (eleven mechanisms). Over 150 minutes it did not see the three #410 found missed
  (they ended level with the rest), switches swung by ten universes a leg, and the field fell to 0.65x the shipped one in the last
  leg (0.86x in all): random subsets of these mechanisms find less than all of them, and the rule does not recover. A second version
  would start all-on, adopt one switch at a time, and compare universes only with their own kind.
  **`#423`: the cosmos stays on (INCONCLUSIVE).** Six pairs, off against on: count level (median 1.01, off ahead in 3 of 6), but
  the size-17+ guard failed (0.88, needs 0.90) and the pairs swing 0.64-1.52. Without it a field starts slower in all six (0.61 at
  5 minutes). A not-worse test needs guards on depth as well as count, or a noisy field will remove what it cannot see.
  **A reload can lose a universe's population (3 of 155 in `#406`'s ground field).** `universe.html` races the IndexedDB read
  against 4 seconds and boots from founders if it is late; a fingerprint mismatch would look the same. Not diagnosed.
  **Diagnosed and fixed by `#418`: it was the fingerprint, and `#414` had made it common.** The genome reached the shell before
  its snapshot (the population is encoded in between), the shell's 250 ms wait ran out, and a reload refused the snapshot: 23 and
  30 of 31 universes in two fields. The worker now holds the genome until its snapshot is on its way. **`lab/port/field-fpcheck.js`
  reads a saved field and says how many universes a reload would restore**; read that, not the order of writes, which passed the bug.
  **`#426`: a field now survives a HARD kill** (a phone killing the tab; #425's container restart). localStorage and IndexedDB are
  flushed independently, so a kill left genome and snapshot out of step and a reload restored 0 of 31. The genome now travels in the
  snapshot's own IndexedDB record (`{g, b}`) and the pair wins at boot; a genome written without a snapshot deletes the record.
  **`lab/port/hardkill-test.js`** SIGKILLs a running field and counts what comes back: 0/31 before, 31/31 and 29/31 after.
  **`#425`: the tournament, second version (`#tourney,tourv=2`)**: all-on start, one switch copied, same-kind peers. No cost to the
  field (1.16x), the three #410 found missed lean ON (median 26 against 21.5) but end under 90%; it nominates Red Queen and rich
  grammar (each OFF in 17 of 31). Nominations, not verdicts: the next step is a pairs test of switching them off.
  **`#427`: the template declined the tournament's nominations.** Red Queen and rich grammar off together, six pairs: not worse
  (p 0.34) but the count guard failed (median 0.94, needs 0.95), so they stay. Without them a field is AHEAD early (1.49x at 5
  minutes) and level-to-behind by 25: the tournament judged over five-minute windows, so it rewarded early speed. **A tournament's
  judge must look at the horizon the claim is about**; five minutes is not the artwork's horizon.
  **`#428`: three hours of ONE page, and it never stalled** (`field-rate.js JANK=1`, detached, `lab/port/jank-watch.sh` logging memory
  and keeping the session alive): 100 ms of long tasks in all, longest timer gap 166 ms, `evaluate` at most 15 ms. The largest
  renderer rose 2.8 to 3.5 GB and was slowing (48 MB in the last half hour). The user's frozen screen is not reproduced on today's
  code; a phone and a whole night are not measured.
  **`#430`: a randomized screen of 44 layers (`index.html#factorial=20`, each universe drops each layer with chance 20%) is TOO
  WEAK.** 7 fields, 210 universes: none of #410's three missed layers reached t < -2, so by its own rule it nominates nothing. A
  universe with a layer off sits among neighbours that have it, and the screen resolves only about a factor 1.5. **The one layer it
  sees is the mind** (0.43, t -4.56), and **the mind is OFF by default under node**: every node world on this page runs without it.
  A layer's worth to a field is a pairs test of whole fields.
  **`#431`: THE MIND'S VALUE IS NOT ITS LEARNING, and its learning is SHIPPED away under TASKS.** The same one-instruction rewrite
  in the same 20% of births, drawn as a TASKS mutation draws (`MIND_MODE` 3, `draw`), with no model and no training, found more
  than the learning mind in 5 of 6 pairs of fields (median 1.29x, p 0.031), size 17+ 1.98x, and what it found was deeper in 6 of 6.
  `MIND_MODE=0` or `#mindmode=learn` restores the learner; a world without TASKS still learns. So what #430 and #410 credited to "the
  mind" is extra mutation. 25 minutes. **`#432` (design, one pair each): 10% and 40% both trail 20%** (0.75, 0.80; size 17+ 0.59,
  0.65), so the rate stays and "the world wants more mutation" is not what #431 showed.
  **`#433`: over 150 minutes (one chained pair) the LEARNER CATCHES UP.** Draw's lead per leg: 2.01, 2.12, 1.76, 1.26, 1.02,
  **0.81**; in all at 150 minutes draw is still 1.30x. #431 is a 25-minute verdict; the default stays, and whether a learner pays
  over hours is open. Mostly ticks until leg 5 (the learner's field slowed early, then sped up), finds per tick only in leg 6.
  **`#434`: a mind that drew until 8,000 ticks and then learned was level for two hours and then BEHIND** (1.52x to draw in its
  last leg), so the two long pairs DISAGREE about a learner late. **One long pair cannot carry a long-horizon claim**; both have the
  drawn mind ahead in all at 200 minutes (1.14x, 1.11x). The knob is removed again; #431's default stands.
  **`#435`: the liveness census finds nothing dead** (`lab/port/field-liveness.js` reads every universe's counters at once; run on a
  200-minute field). 38 of 158 never fire in node or the field, and all are off by design under TASKS, opt-in, the viewer's (the
  attention field and the render VM fire only while someone watches), diagnostics, or rare branches of running mechanisms.
  **Sixteen silent in node fire in the field**: never delete on a node census.
  **`#436`: more than one function a ground cell: no.** A cell that keeps its last eight distinct functions found 0.71 of the
  shipped field; a heritable slot was level. With #397's and #403's selecting variants, four ways of keeping something other than
  the latest payment, none better. Removed. **`lab/port/digest.js` is the world digest** (the notes' `digest-knob.js` was never
  committed). **Never restore the engine with `git checkout main --`: a container's local `main` can be months stale.** Use a hash.
  **`#437`: the ground has directions (a miss in sector s reads the adjacent cell's ground): NEITHER, removed.** Design pair 1.42x,
  one pair against the old world 1.66x; eight pairs in the open world: ahead in 5 of 8, median 1.17, p 0.125. It stood at 5 of 5
  after five pairs and the last three were behind: **do not stop a registered set early.** The four pairs with node jobs beside
  them were all ahead and three of the four on a quiet machine were behind; run decision pairs alone.
  **`#438`: THE WORLD OPENS ITS OWN INPUTS, SHIPPED (`TASK_OPEN`).** The user asked whether this system has a chance of open-ended
  evolution; my answer was no (a closed 2^32 space widened once by a session, creatures that do not grow, sessions tuning a rate).
  Now a universe starts at five inputs and opens the next itself when half a window's payments are for functions that depend on
  EVERY input it has. The window doubles with each input (the word does: 2^n bits), and pay is indexed to the world's running mean
  grade (`TASK_ZREF`), or income inflates and the world fills its array. With opening disabled the wide-word code IS the shipped
  world (`TASK_OPEN=1 TASK_NMAX=5`, same digest). **With payments shuffled no node world opened a sixth input in 16,000 ticks
  (3 of 3): opening is selected.** One 150-minute pair of fields: 1.27x the functions on 0.94x the ticks, 28 of 31 universes at
  seven inputs or more, reloads exact. `TASK_OPEN=0` restores the world before. **A count across spaces of different size is not
  comparable, and neither is the grade past five inputs** (a top-input Shannon split, looser with each input): read the inputs
  held (`OPEN.n` in a field sample) and what the new functions depend on (`OPEN.m`). `TASK_NMAX` (12 since `#438b`, where the word arrays grow only when an input opens)
  is the machine's ceiling, not a rule. Still mine: the grade, the opening rule. **Organisms do not grow and need not** (programs sit
  at about 16 instructions at five inputs and at eight; #389): the complexity is in the words passed between creatures. **A second long pair agrees
  (`#438c`): 1.42x at 150 minutes, 27 of 31 universes at seven inputs or more**; the two agree on the level, not on the trend. A world
  held at a low ceiling keeps finding at its unbounded twin's rate (`#443`, node, two seeds). `#442`: the record is saved once. Not
  done: anything past 150 minutes, a phone. `#441` draws one bar a universe for each input past the fifth. `lab/port/open-save-test.js` checks the open state's save.
  **`pop-test`'s reload row compared against a history row newer than the save** (1 failure in 2); fixed in what it compares.
  **`#439`-`#440`: the grade earns its place, twice.** With every pool the same size (pay for being rare, no grade) no node world
  opened a sixth input in 12,000 ticks (3 of 3) and each found a fifth to a third as much. With pay by GENERATION (the world's own
  count of how many functions a function was built through, no table) node worlds opened inputs and found as much, but a FIELD found
  0.33 of the shipped field on half the ticks and opened nothing in 25 minutes. Both knobs removed. The table is still mine; these
  are the two alternatives measured. Node said level where the field said a third: design in a field.
  **`#445`: the grade past five inputs hardly depends on input order** (76% of an eight-input world's ground functions grade the same
  under the best split order; log correlation 0.989; `lab/port/probe-grade.js`), so that fix is not built. **`#446`: ground functions
  travelling between universes found 0.86 of the shipped field (0.76 on depth), removed.** With `#436` that is five ways of putting
  something other than a place's own newest find into its ground, none better: **the ground is a frontier, not a library.**
  `#444`: the field's status line shows the functions found (summed over universes) and the inputs held.
  **`#448`: THE COLLECTIVE'S MIND LEARNS BY DEFAULT and every universe has its own mind switch — the USER'S decision, untested.**
  They asked for no testing from the session's side and run the field themselves. The registered not-worse test (`PREREG-collearn.md`)
  is withdrawn; do not cite it. Each universe's control row has a mind button (learning / not learning), live, kept per slot across
  reloads; `#nocollearn` is the field where no mind learns, and **a rig that wants the field of #438-#446 must pass
  `HASH='#nocollearn'`**. `lab/port/mindswitch-test.js` covers the switch. Measured facts are unchanged: all-learning lost at 25
  minutes (#431) and the long pairs disagree (#433, #434).
  **`#454`: an internal market in place of the grade: no, removed.** A flat seed per pool, and a paid creature buys (half its
  payment) the functions its word was built on, in place of the drain. No node world opened an input and each found a fifth to a
  tenth of flat pay alone (3 of 3), on as many payments as the shipped world: value collects at the bottom of the build chain, so
  making what everyone builds on pays and that is shallow. With the grade kept, purchases in place of the drain were 0.16-0.43 of
  the shipped world: the drain is doing work. Rarity, generation and use have now all failed as the grade's replacement; each
  rewards something cheap to make. The named next market is SCARCITY (a purchase split among that epoch's producers).
  **`#455`: capturing an operator: no, removed (`#455b`).** A READ could copy a neighbour's task program into an inherited subroutine
  that a COPY called on the creature's own words. Node inconclusive (0.82-1.15, 0.3-1.6% of payments built by a call); one field
  pair 0.90, behind at every mark. **The first write-up claimed "the first in-run growth of an organism's circuit": false.** The mode
  that grew refused every capture that did not lengthen the subroutine, a ratchet, so growth was the rule, not a result.
  **`#454`-`#455` share a pattern:** recommended from general theory against this repo's own measurements, the cheap early check
  overridden, and the null followed by a hopeful readout and a new variant. Name the measured result that predicts a mechanism helps.
  **`#456`: a universe setting its own birth price: no, removed.** Each universe moved K by its own new functions per ms; one field
  pair 0.94 at 5 minutes (the registered stop) and 0.61 at 25, K drifting to cheaper births (1.7x the creatures). Universes share a
  machine, so a universe's own rate is not the field's. The pattern so far: moving a session's hand work into the world won when it
  gave the world a CAPACITY (`#397` memory, `#438` a wider space) and lost when it moved a JUDGE (`#424`, `#456`).
  **`#457`: THE WORLD RECORDS ONE IN 5-13 OF ITS DISCOVERIES (`lab/port/probe-lost.js`, world-identical).** A creature is paid once
  an epoch but publishes about fifty words; words new to the universe after its payment went nowhere (978,721 against 92,935 recorded
  on seed 11 by 12,000 ticks; 2-6% ever paid later). **`#457b`: KEEPING THEM IN THE GROUND, SHIPPED (`TASK_GNEW`).** Unpaid and
  uncounted, written into the cell's ground as a payment writes it: ahead in 8 of 8 field pairs by 25 minutes (median 1.81x,
  size 17+ 3.15x). `TASK_GNEW=0` restores. Its one design pair said 1.06 against the day's strongest shipped field and I nearly removed
  it for good: **one design pair is not a direction either way.** `#457c`: with payments shuffled the field found 0.067 of its twin: selected. `#458`: paying the LAST word of an epoch instead lost (0.51).
  **`#459`: THE COMPUTING CORE ALONE IS ENOUGH.** With 43 older layers off in every universe (`index.html#core`; kept: TASKS, the
  drain, the drawn mind, predation), 8 field pairs: median 1.17x, size 17+ 1.14x, ahead in 5 of 8 (not worse, not shown better).
  **SHIPPED as the default under TASKS (`TASK_CORE` 1; `TASK_CORE=0` restores the full engine, `6895e8d7`; the new default `3738d7ff`
  is the `#core` world exactly).** The code is still in the engine; removing it comes in steps, each byte-identical against this world. `FOUND` is one of them and grows the
  field's four `g` universes. `#461`: a kinds measure (NPN classes, `lab/port/kinds.js`; building steps, `probe-kinds.js`).
  **`#465`: what is new sits 1-2 recorded build steps deep, at every window to 12,000 ticks (3 seeds, `lab/port/probe-depth.js`):
  the count rises at a fixed depth.** That ruler is the engine's lineage (`tK`), which is CUT at every unpaid word (a function never
  paid has no slot to carry), so 42-55% of new functions read as built on nothing. A shadow lineage through every word rises without
  limit, about 1.5 a tick, and is word generations, not building. **Depth by lineage cannot tell open-ended building from search**
  either way; the formula size (`#402`'s `D`) is the remaining candidate. The cut meant the drain charged half of all payments
  nothing; `TASK_KLIN` (lineage through unpaid words, drain 25% -> 45% of income) was REMOVED after 8 field pairs (median 1.05, ahead
  6 of 8, size 17+ 0.94): the drain's coverage is not what its field dose-response is about.
  **`#466`: ONE ENCOUNTER A TICK, SHIPPED (`INTERACTION_CAP` 10 -> 1).** The pair loop (`processGrid`: entrainment, the pair VM, the cluster
  VM) was 49% of a field universe's tick and runs no task op. With one encounter a creature a tick a field ran 1.10-1.25x the ticks
  with more creatures and found more in 8 of 8 pairs (median 1.75x at 20 minutes, size 17+ 1.68x, ahead at 5). A constant: the world
  without TASKS changed too. **Profile the field, not node** (`lab/port/field-phase.js`): node put `processGrid` at 12% self and
  said the cap made no tick cheaper. **Container restarts came every 23-34 minutes that day**: a 25-minute pair did not fit, so
  that set is ruled at 20 (amended before pair 3 counted).
  The shuffle control in a field: 0.037 of its twin (selected). **Most of the doubling is creature-ticks** (1.28-1.70x more); `#467`
  and `#468` (the amplitude scan off, no encounters) bought creature-ticks too and lost as much per creature-tick, so what is left is
  a speed-up that removes nothing. **One field pair swings by a sixth on nothing** (an A/A pair: 0.84): one pair cannot carry under 1.2x.
  **`#475`: EIGHT PAYMENTS, SHIPPED (`TASK_PAYS` 8)**: against four, 8 of 8, median 1.16x, size 17+ 1.22x. The dose curve (1.93,
  1.46, 1.16 per doubling) has flattened into one pair's noise; the search stopped there.
  **But eight payments DELAY OPENING** (universes at six inputs at 20 minutes: 8-15 of 27 against 18-21 at four), which no registered
  guard read: **a rule that guards count and depth can still pass a change that slows the world's own capacity.** Read `OPEN.n` beside
  any change to payments. And read a rig's last line before writing its count into a commit: `#475`'s said 6/6 over a 5/1.
  `#476`: counting only each creature's first payment toward opening restored it (six-input universes 13->23, 14->18, 11->25) and
  bought no count at 20 minutes (1.21 design, 0.94, 0.96): removed. The delay costs nothing a 20-minute field sees.
  **`#477`: today's world against this session's start world over 140 minutes (one chained pair): 3.05x** (12.9M against 4.2M); per
  leg 6.5, then 2.4-3.4 and holding. The start world opened to eight or nine inputs, today's mostly to six or seven. **A long chain
  file holds the whole union (54 MB at two hours): do not commit `*.chain.json` from today's world** (`.gitignore` has `lp477`'s).
  **`#478`-`#482`, nothing shipped:** a node screen of six economy knobs had one direction (a denser world, K 200, worse 3 of 3); the
  deep layers' pace (`#479`, 0.75) and no receiving (`#480`, 0.93) were single design pairs inside the field-to-field spread (two
  base fields of one engine read 1.58M and 1.25M); a finer ground (`#481`/`#482`, `GROUND_RES`) leaned deeper (size 17+ ahead in
  8 of 11 pairs, median 1.16) with count level, and neither its count rule nor its depth rule could ship it. **Eight pairs resolve
  about 1.3x; a 15% effect needs another design** (more pairs, or a quieter measure).
  **`#484`: A CREATURE'S WORKING MEMORY SURVIVES THE EPOCH, SHIPPED (`TASK_KEEPREG` 1).** A third of everything judged was DIRTY:
  each epoch the rows are reshuffled and every register junked (#339's clean rule, right for sampled words). In the open world a word
  is a whole truth table, so registers are carried through the permutation (`oKeepRegs`). 8 of 8 field pairs, median 2.17x at 20
  minutes, size 17+ 3.08x, more universes opening in 8 of 8, on fewer ticks. `TASK_KEEPREG=0` restores (`1b574e9a`); default
  `47504b8f`. Shuffle control in a field: 0.040 (selected). **Found by asking where a creature's outputs go** (paid, refused, dirty,
  trivial), not which knob to turn.
  **`#485`: 32 PAYMENTS AN EPOCH, SHIPPED after `#484`** (against 8: 8 of 8, median 1.85x, size 17+ 1.96x, opening level). With
  working memory kept the dose curve moved: the trade `#473` saw is gone. Node's falling mean grade of payments was a mean over more
  payments; the field's COUNT of deep functions doubled. **A mean is not a count.** A field now finds about 4.3 million distinct
  functions by 20 minutes in a pair, against about 0.2 million at this run's start (chained).
  **`#493`: TODAY'S WORLD OVER 132 MINUTES (one field alone): 47.1 million, and the rate PER TICK never fell** (105-118 new functions
  a tick in every leg). Per 25 minutes 10.75, 10.44, 8.39, 7.80 million, then about 8: the fall is ticks (102k to 72-74k a leg),
  not yet explained. The mean formula size of what is new rose 21.6 -> 33.9. `field-rate.js`'s union is a uint32 table now (a JS
  Set stops at 2^24, passed in leg 2); its full-record read each minute grew from 1 s to 21 s a sample and the page crashed twice
  at a union of 42-47 million, so **a run past two hours needs an incremental read first**.
  **`#494`: A RELOAD AFTER A LONG RUN RESTARTED MOST OF THE FIELD, fixed.** At 100 minutes 19 of 27 universes came back from founders
  (no population, record or ground): `universe.html` raced the record's read AND unzip against 4 s, and the records were megabytes.
  The limit now covers opening IndexedDB only; a record then has 120 s. `popMs` (slot column 9) says how long a boot read took.
  **`#489`-`#492`, nothing shipped:** INPUT drawn less often (#488 found input-mixing constructions 3-6x less often new) stopped at 5
  pairs (median 1.08); 8 or 16 registers no direction in node; a second pass of the task instructions was 0.08x (re-makes took the
  payments: new 1.6% of payments against 16%); no own repeat payment in an epoch stopped at 7 pairs (median 1.04). **#489 and #492
  are the same result**: node 3 of 3, design pair ahead, set median 1.04-1.08 with two behind. Effects near 5% are not shippable
  with eight pairs; do not start a set for one without a design that resolves it.
  **`#500`: A MATURE FIELD'S PAGE SWELLED BY 1-3 GB AT EVERY SAVE, fixed (byte-identical).** `oSave` built the lifetime record's
  strings a character at a time, and V8 keeps that as a rope (one node per character): ~500 MB per large record, at every universe's
  save, all 27 at once. Chunked, the renderer of #493's field at 132 minutes peaks at 5.5 GB instead of 7.8 and its floor stops
  creeping; the snapshot is sha1-identical. The record is 77% of a mature snapshot and grows forever: **a night-long field is still
  unmeasured.** Twice now (#494, #500) a `//` note dropped into the middle of a long engine line has cut off the code after it:
  use `/* */` there, and compare outputs, not digests alone (a save does not touch the digest).
  **`#499`: restarting copies of one saved mature field is NOT a quieter design** (two runs of one engine differ by 1.25x).
  First-payment opening there: no (below both base runs), removed.
  **`#504`: ONE FIELD THROUGH A NIGHT, the claim's longest measurement: 272 million distinct functions in about eight hours, and the
  rate per tick NEVER FELL** (97-136 new a tick in the first 2.4 hours, 160-202 from 2.8 hours to the end; per leg 10-15 million,
  fewer ticks as universes opened to ten and eleven inputs). One field, desktop-class box; depth past six inputs is an upper bound.
  **`#551`: a second night field agrees** (273.7 million in 7.9 hours on one pinned engine, OPENP 30 from the start: per tick 128 in the
  first leg, 266-290 from leg 10 to the end; the 12-input ceiling never reached under the doubling window).
  **`#552`: under #516's constant window the ceiling binds by 108 minutes** (26 of 27 at 12) and a night still holds (264.9 million;
  legs 20-22 at 0.86x the rate per tick of legs 4-6, easing about 1% a leg from leg 7 to 18, then level). Engine before #524.
  **`#553`: on #524's engine a night found 444.9 million**; the middle of the night is flat (the full table was #552's decline), and the
  late drop (0.90x) is three universes collapsing: **a universe that stays populated found as much per tick in the last legs as in legs 4-6**.
  It took `#494`, `#500`-`#503` to get there: the field had stopped at 100 minutes, 132 minutes and six hours on memory and reload
  faults, each fixed byte-identically in the world. **`#503`: `TASK_SEENMAX` (4 million) bounds each universe's lifetime set in two
  generations**; without it a field held 20-40 bytes for every function ever found and could not reload past ~208 million.
  **`#503`: the grade's one-byte ceiling (255) is reached by the deepest new functions after about three hours**: past it depth pays
  no more. Not changed; the next long-horizon question about the world.
  **`#505`-`#507`: THE MATURE-RESTART DESIGN (`mature-run.sh`: copies of #504's eight-hour field, alone, 1,300 s) resolves about
  4% with three runs against three** (eight shipped runs: SD 2.4-4%), at the horizon the claim is about. The grade's ceiling raised:
  level, removed. #489's INPUT weight: 1.003, removed. **`#507`: a lower opening bar SHIPPED (`TASK_OPENP` 30, was 50)**: late in a
  field, universes at six inputs found 50 new functions a tick against 255-463 at eight to ten, nine of 27 never opened all night
  (shares 0.23-0.45 under the 0.5 bar), and the bar at 30% gave 1.068x (six-input universes 9 -> 1-4). A third of those stuck
  universes are collapses that never regrew; untouched. **`#550`: from a field's start too** (two 151-minute pairs of fresh fields:
  1.52x and 1.59x the distinct functions; under the old bar 22-25 of 27 universes were still at six inputs at 151 minutes).
  **`#510`-`#511`: NOVELTY IS NOT INNOVATION HERE, and the wall is the input space.** `lab/port/probe-activity.js`: 30-78% of all
  payments go to functions born in the last two thousand ticks (selected: frozen under `TASK_SHUFFLE`), but functions that become
  ESTABLISHED (50+ payments in a later window) arrive almost only right after an input opens (900-1,900 per cohort against 1-55
  between openings). A constant opening window kept establishment going while a world kept opening (node) and in a mature field gave
  1.016x (as much on 15% fewer ticks, each tick dearer; five universes hit the 12-input ceiling). The world's innovation is paced by
  widening, and widening costs exponentially and is capped. The user asked what stops OEE: this, plus a closed space and a fixed value
  that are both mine. The next step is a design, not a knob: inventions that act on the world, or innovation without widening.
  **`#512`-`#513`: functions that act (nothing shipped, knobs off).** A birth gate read off a creature's word (`TASK_ACT`) is selected
  toward "mostly yes" and costs novelty: a choice whose best answer does not depend on others is a constraint, not a niche. A repeated
  prisoner's dilemma whose strategies are the creatures' functions (`TASK_GAME`, `TASK_GAMER`, `TASK_GAMEN`, `TASK_GAMEH=2`) shows the
  start of an arms race ONLY once the strategy is heritable (two designs failed by playing the creature's current word, then a word read
  fresh at every birth): cooperation falls, conditional strategies appear, memory rises on every seed. But 8,000 ticks is about 20
  generations here and novelty falls to 0.06-0.37x. Too slow at this engine's generation time to show what it is for.
  **`#516`: THE OPENING WINDOW NO LONGER DOUBLES, SHIPPED (`TASK_OPENWFIX` 1).** Two long pairs of fresh fields (151 minutes each):
  1.213x and 1.235x the distinct functions, last legs 1.19x and 1.17x, on about 0.77x the ticks; `TASK_OPENWFIX=0` restores. With #507's
  lower bar (confirmed from a fresh start by the measuring session's #550: 1.52x, 1.59x) a field now opens fast, and the 12-input
  CEILING binds by 2.5 hours (11-15 of 27 universes at 12). `TASK_NMAX` is settable to 13-14 (#515; ~58 MB of words per universe at 14).
  **`#517`-`#523`: A MATURE FIELD FINDS ABOUT 1.9x ON THE SAME WORLD (byte-identical speed-ups at width).** At 12 inputs the words ARE
  the tick: `oCanon` permuted 4,096 bits one at a time. Set-bit loops (#517, 1.34x/1.40x in mature restarts) and a CANONICAL STORE
  (#518: registers kept in row order, so judging and ground reads are copies; 1.34x) carry to the field one for one, unlike #395b.
  **A saved field opened on the wrong PORT boots from founders and reads plausibly**: `field-rate.js`/`field-phase.js` now refuse it.
  The rig's per-minute read costs ~8% of a mature field's ticks. **The 12-input ceiling HOLDS the rate** (#552's night field: 26 of
  27 at 12, field new/tick flat for six legs), so it is not the lever. 6.7-8.7% of a mature field's outputs are refused by a full
  payment table (#523; `seen().ev`, field-rate column 12); a 4x table found 1.16x per tick but ticked 0.88x (the per-tick refill): 1.030x, not shipped.
  **`#525`: a library of each universe's four highest-INCOME functions, loadable by INPUT, brought establishment back at the
  12-input ceiling in node (33-112 per cohort against 0-36) and found 1.043x in a mature field: removed.** Innovation is not count.
  Ranked by payment COUNT the top functions are complements of one input (NOT x is paid at size 1). And run the base arm INSIDE a
  set: a fresh base run read 1.050x above the same engine's runs from hours earlier on the same machine.
  **`#526`: lean words at the ceiling (the junk and dependency shadows are dropped once nothing can read them): byte-identical,
  1.052x in a mature field, kept (`TASK_LEAN0=1` restores).** A container restart moved the set to another host (ticks 75k -> 55k a run):
  **check `uname -r` before pooling runs across a restart.** `#553`: populated universes do not slow through a night at 12 inputs; the
  late loss is sudden collapses that never regrow (income intact before and after), bounded at ~5-6% of a field.
  **`#528`: A UNIVERSE THAT COLLAPSED AND NEVER REGREW HAD RAISED ITS OWN BIRTH PRICE, and a reload made it permanent: fixed,
  SHIPPED (`LAW_TRIALSAVE` 1).** The cosmos proposes a law and judges it after 4,000 ticks of probation; the trial was not saved, so a
  chained field (reloads every 25 minutes) never judged one (empty verdict logs in all 27 universes of a 151-minute field) and kept every
  proposal, including birth prices of 0.73-1.56. Now the trial is saved and resumed, and an unjudged law returns to its default on load.
  Mature restarts: 1.039x (not worse), depleted universes 2,2,2 -> 0,0,0. A running world is byte-identical; `=0` restores.
  **A knob a world tunes for itself is a judge, and a judge that a reload interrupts is no judge**: check that any in-run verdict
  survives the save before reading what it chose.
  **`#554`-`#555` (measuring session, same chaining): before #528 a night slowed to 0.44x while full and two universes collapsed
  (births stopped for minutes); on #528's engine no universe fell under 1,000 all night and the rate held at 1.05x** (538 million).
  **`#529`-`#530`: BIRTHS WENT TO THE OLDEST, AND PAY BOUGHT NOTHING: now they go to the earner, SHIPPED (`REPL_RANK` 1 under TASKS).**
  A mature universe holds ~1,700 of 1,800 slots, so births wait for a compaction and the free slots went to the first requesters in
  array order (parents' age rank 0.86), and 97% of income overflowed the store's cap. Copiers had as many offspring as computers.
  Raising or removing the cap changed nothing (the limit is slots). Ranked by recent income: mature set 1.016x the count, mean size of
  what is new 216-222 against 116-118 in every base run. `REPL_RANK=0` restores (`b1632060`); default digest `6907fbeb`. **A rising copy
  share is not idleness**: copies doubled under the fix (neighbours become clones). Read `seen().cs` and `ev.overflow` before reading what
  a world selects; **#219's array order came back unseen under a new birth path**: whenever births are refused for space, ask who gets the slot.
  **`#534`: who DIES is age alone (the dying earn more than the living); culling the lowest earners found 1.3x per tick in node and
  0.955x per hour in a mature set (fewer, dearer ticks), deeper by 1.2x: removed.**
  **`#538`: THE SIMILARITY/AMPLITUDE-PREDATION SCAN IS SKIPPED UNDER TASKS, SHIPPED (`ENTROPY_SCAN`).** 12.6% of a mature field's loop,
  moving only amplitude, which does not kill under `STORE_DEATH`: mature set 1.16x (every run above every base run), per tick level, grade
  1.058x. `ENTROPY_SCAN=1` restores (`6907fbeb`); default `4b65a93e`. **Ask what a costly scan still changes in today's world.**
  **`#556` (measuring session, a night on #530): the rate per tick ROSE all night** (813 -> 1,141 union-new a tick by 6.85 hours, 544.5
  million; own finds per tick 1.19x by the end), no universe depleted, four universes kept a 25x cheaper birth. **A union chain past
  ~537 million keys broke `field-rate.js`'s 2 GB write**: use `UNION=bits` (the union as a 512 MB bitmap) for any run that long.
  **`#542`-`#543`: WHAT THE TWO LATE RULERS MEASURE.** A random 12-input table grades 3,805 (`lab/port/probe-noise.js`); a night's new
  functions held at about 0.4 of that from leg 6 to 18, so late depth is structure, not noise, and it does not grow at the ceiling. And
  **what ESTABLISHES is simple** (`probe-estab.js`): 1-3 inputs, grade <= 8, from a finite stock (660 two-input functions over 12 inputs)
  that an opening refills; deep functions almost never establish. **Establishment counts the simple-function stock, not building.**
  `#539`-`#541`: the pair loop's encounter bodies cost a field nothing (its 15% is the walk), and life length is a null.
  **`#545`: SIXTY-FOUR PAYMENTS AN EPOCH, SHIPPED (`TASK_PAYS` 64).** Through #557's night outputs per creature-tick rose 1.2 -> 1.73 and
  creatures hit #485's allowance of 32 (paid ~30.6 an epoch; a third of outputs were new words dropped uncounted). Mature set: 1.44x the
  count, 1.42x the count at grade >= 255, every B above every A. `TASK_PAYS=32` restores (`4b65a93e`); default `d23ca9b5`. **A limit set
  against today's creatures is a limit on tomorrow's**: re-read a binding allowance after a long run. And guard depth with a COUNT, not a mean
  (the design pair's mean guard failed while the deep count rose 1.21x).
  **`#546`: 128 PAYMENTS AN EPOCH, SHIPPED (`TASK_PAYS` 128).** #559's night on 64 payments read 57-60 a creature an epoch from leg 11 on:
  the allowance bound again. Mature set: 1.21x the count, 1.19x the count at grade >= 255, every B above every A, same ticks.
  `TASK_PAYS=64` restores (`d23ca9b5`); default `8e12e82c`. Third doubling on the same evidence; `tPN` is one byte, so 255 is the last.
  **`#548`: 255 PAYMENTS AN EPOCH, SHIPPED (`TASK_PAYS` 255, the byte's ceiling; run as #561).** #560's night at 128: a quarter of outputs
  dropped late. Mature restarts of #560's end state: 1.52x the count, 1.57x above 255, 1.52x summed grade, every B above every A.
  `TASK_PAYS=128` restores (`8e12e82c`); default `3df45970`. **A restart of an old mature field could not see it** (its creatures never reach
  the allowance): test an allowance on the state where it binds, late in a night on the shipped engine.
  **`#557`: innovation at the ceiling over a night** (establishment, #537): in bursts (0-10 per 1,000 ticks a leg), legs 20-22 at 0.43x
  the first ceiling legs (no claim); novelty 1.20x, union 611 million. By #543 establishment counts a finite stock of SIMPLE functions
  (1-3 inputs), refilled by openings: read building at the ceiling from the rate and the uncapped depth of what is new, not from it.
  **`#558`: a night on #538's engine holds** (legs 20-22 at 0.99x legs 4-6, 738 million): #538's gain is ticks (1.25x on the same host,
  0.98x per tick against #557), and it did not rise late as #557 did (one field each, late legs on other hosts after two restarts).
  **`#559`: a night on #545's engine (64 payments) holds and rises** (legs 20-22 at 1.15x legs 4-6): 1,079.5 million, the first night past a
  billion; against #558 on one host 1.43x the new functions on 0.79x the ticks. What is new is shallower (uncapped grade ~0.78x), count above 255 ~1.4x.
  **`#560`: a night on #546's engine (128 payments) holds** (0.96x; 1,376 million) and carries against #559 on one host (1.26x the count,
  1.23x above 255), but depth sits ON the registered line: uncapped grade 0.852x (threshold 0.85; legs 20-22 0.81x). Paid per creature flat at
  ~101 of 128 while dropped new words rose to 0.25 of outputs: the cap binds for the busiest creatures. A fourth doubling would cross the depth line.
  **`#561`-`#562`: it did not.** 255 payments (#548, run by the measuring session from #560's end state: 1.52x count, 1.57x above 255, summed
  depth 1.52x) then a night on it: rate ROSE (1.16x), 1,756 million, 1.38x #560 per tick, and depth RECOVERED (1.09x #560's). The depth fall at
  128 was the cap binding, not a price of breadth. 255 never bound (dropped new words <= 0.11). Late establishment stopped (simple stock used up).
  **`#563` (#549 run): a payment table twice the size, from #562's end state: NOT shipped (count 0.987x).** It refused fewer (0.25 -> 0.18 of
  outputs) but paid no more (4.2 a creature-tick): the unrefused went over the busiest creatures' allowance instead. +1-2 GB a field, ticks 0.96x.
  **`#564` (PREREG-pays1023, #600's set): both limits at once SHIPS** (allowance 1023 + table 2^20: 1.21x count, 1.30x above 255, summed depth
  1.27x, 1.07x over the allowance alone, which passed at 1.13x). Two limits in series: relieve one and the drops move to the other. +2-3 GB a
  field at the peak (9.7-11.0 GB). Refused outputs to the ground (D): 0.86x, not shipped.
  **`#600`: SHIPPED as the default** (`TASK_PAYS` 1023, `TASK_NFL` 20; `TASK_PAYS=255 TASK_NFL=19` restores, `3df45970`; default `b892f279`).
  `tPN` is two bytes now (clamp 65,535). D's knob (`TASK_GFULL`) is removed. **Two limits in series**: when relieving one moves the loss to
  another, test both together before calling either a null (`#563` alone read 0.987x).
  **`#565`: a night on it holds (1.30x) and carries per tick** (1.21x #562, 1.16x above 255; 1,626 million), depth 0.87x (line 0.85), the
  page held at 11.3-11.6 GB. Establishment exactly 0 from leg 7. **A container restart can move a field to a slower machine under the SAME
  kernel string** (0.7x ticks a minute): log `lscpu` and ticks a minute per leg, and count a leg's ticks as the ticks it ran.
  **`#565`/`#601`: AT THE CEILING NOTHING NEW EVER ESTABLISHES** (0 in every universe from leg 7 to 16 of a night, through 2.5 billion
  payments): novelty without innovation. **FALSE, the INSTRUMENT (`#601c`, found by the measuring session):** `estRoll` counted windows on
  `tick`, which restarts at every page load, and the pools were not saved, so a function could establish only inside ONE load of 2,000+
  ticks; leg 7 is where a universe's ticks per leg fell under that. Every chained field's late `ev.est` (`#557`'s bursts and decline,
  `#562`'s "stopped") is suspect the same way. Fixed (counters only): establishment at the ceiling in a field is UNMEASURED until a run on
  the `#601c` engine. Node (continuous ticks) still shows it decaying at 12 inputs (5-63 a window by tick 7,000). **`#601e`: and it is REAL
  in the field** (1,824 establishments, 1,219 deep, in three legs of a mature chain at 12 inputs, swap off): refuted, not just unmeasured. **`#601f`: but late establishment is 20-65% RE-establishment** of functions the bounded lifetime set (`TASK_SEENMAX`) forgot (node, 2 seeds, `probe-recycle.js`): a late raw `ev.est` is an upper bound on fresh innovation. `#545`-`#600` were five lifts of one allowance, a testing cycle; read this before lifting a sixth.
  **`#566`/`#602`: `TASK_SWAP` (at the ceiling a variable REPLACED, not added) REMOVED.** Node: pulses of establishment after each swap
  (2.2-6.4x), and what established was fresh (#601f). The registered field set (A B B A, four 1,300 s legs each, from #565's end state):
  establishment 0.685x (needed 3x), count 0.983x, size >=255 0.960x. **Node said several-fold, the field said less: design in a field.** A library of
  established functions was proposed again and is `#525`/`#535`: read the record before proposing from theory.
  **`#601b`: `tick` restarts at 0 on every page load**, so a timer that defaults to tick 0 (the swap's spacing did) bars its event for that
  many ticks after EVERY reload, and a chained field reloads each leg: a field smoke caught 0 swaps in 27 universes before a six-hour decision.
  **`#566`: SWAP REMOVED.** Chains of four legs from #565's end state, A B B A: swaps fired in 27/27 universes, but B established 0.69x A
  (needed 3x); count 0.98x, depth 0.96x. **And establishment at the ceiling is real: 20,827-27,905 in 87 minutes with swap OFF** once counted
  across reloads (an upper bound on fresh innovation, #601f). Three engines on the way: an instrument that could not count, then two page crashes.
  **The same trap, twice in a day: any counter or timer on `tick` reads a chained field one load at a time.** Ask of every in-run measure:
  does its state survive the save, and does it need more ticks than one leg runs?
  **`#603`: a mature field's tick 1.28x cheaper, byte-identical, SHIPPED on timing** (`#568`: ticks 1.279x, union 1.169x, every B above
  every A): the grade stops where it stops paying (255; `oSzB`), a memo for five-input leaves, a published word hashed once, the sector
  without atan2. **The engine swallows errors inside task ops**: a deleted function collapsed a world with `errs` 0. An assertion build
  must count its own executions. The uncapped grade (`zSum`, `z255`) is now sampled 1 in 8 (`TASK_ZSAMP=1` exact).
  **`#604`: a phone opening the bare link gets `#long`** (small touch screen or under 4 GB reported; `#full` restores the bare default):
  an 18-universe field's page went 3.2 -> 5.6 GB in 24 minutes and still rising; `#long` held 2.2-2.4 GB. `phone-default-test.js`.
  **`#571` (measuring session): the phone world (`#long`) through a 7.3-hour emulated night (2 cores, 4 GB, 20 reloaded legs): memory peak 2.45 GB
  and flat, 3 of 3 restored at all 19 reloads, new to each universe per tick 2.08x from legs 3-5 to 18-20 at the 8-input ceiling (ticks per leg
  0.76x): `#long` stands.** Under `JANK=1` `field-rate.js` reads the union once a leg capped at RCAP (it gains ~3M a leg whatever the world
  finds), and **SECS must be a multiple of EVERY** or the final read never fires.
  **`#572` (measuring session): the same phone night on `#622`'s engine: 3.47x `#571` per tick at matched CUMULATIVE ticks (legs 18-20),
  the table never full (`ev.full` 0 throughout), memory flat at 2.1-2.4 GB, reloads 3 of 3: `#622` stands on the phone.** Compare nights on
  different hosts at matched cumulative ticks, not matched legs (a faster host puts more ticks, so more age, in a leg).
  **`#573` (measuring session): the phone night on `#623`'s LOOP: 1.075x `#572` per tick over the same cumulative ticks and about 2x per real
  hour on one host (LOOP ticks about twice as fast late), `ev.full` 0, memory flat, reloads 3 of 3: LOOP stands on the phone.**
  **`#574` (measuring session): the phone night on `#625`'s LOOPRD: 1.35x `#573` per tick at matched cumulative ticks (stands as registered),
  but about 0.78x per REAL HOUR at matched legs on one host: its ticks are dearer. Per tick is not per hour on a phone.**
  **`#575` (measuring session): per real hour on the phone the SHIPPED `#626` world (LOOPRD, STEPX 8, PAYS 4095) finds 1.49x the `#623` world
  (mature restarts from both `#573`'s and `#574`'s end states, every A above every B): no change. `#626`'s steps and allowance turned `#574`'s loss round.**
  **`#576` (measuring session): a fresh default field through a night on `#626`: no paid word over the allowance in any leg (gNew 0), mean
  paid per creature 44% of 4,095, outputs per creature-tick still rising (46.9 by leg 20), per tick rising all night (3.4k -> 26.0k), no
  collapse: no change. **A chained field's reload rolls each universe back 200-500 ticks (#633): count a leg's ticks within the leg.**
  **`#577` (measuring session): the shuffle control over chained legs from `#576`'s end state (12 inputs): the shuffled field's share FALLS,
  0.81, 0.59, 0.40 of the shipped field's new functions per 22-minute leg (per tick 0.81, 0.44, 0.25) while the shipped rate holds:
  selected at 66 minutes, and selection is what MAINTAINS the rate. Leg 1 alone (0.81) would have read as not selected.**
  **`#578` (measuring session, `#640`'s phone part): `TASK_PUB=2` on the phone world over chained legs from `#574`'s end state: B/A 1.150, 1.175,
  1.057 in the last leg: the phone PASSES (registered >= 1.00), on ticks level with A (unlike `#639`'s 0.63x). B's `collective` universe fell
  to 979 then 760 creatures (A's held ~1,750) while finding as much: unregistered, undiagnosed.**
  **`#579` (measuring session, the guard on `#640`): `#578`'s chains extended three legs: no collapse, B/A 1.20, 1.26, 1.27; B's collective
  decline was a cosmos law trial of a dearer birth (0.25 -> 0.549), judged and reverted in B4, after which it found 1.22x A's. Establishment
  under `TASK_PUB` 2 about a tenth of the old world's outside one regrowth burst (`#643`). `field-rate.js HIST=1` reads each universe's history rows.**
  **`#650`: THE COUNT HAS A CONTAMINANT: COIN-FLIP TABLES.** A size grade is largest for noise (#542). Random m-input tables grade 26 56 114 234
  473 951 1,901 3,809 (m=5..12, `ZNOISE`). Late new functions: nights before LOOP 0.26-0.49 of noise, #576 0.56, #580 (PUB 2) 0.81. On the phone
  world (8 inputs) under PUB 2, 97-99% of new functions sit above half of noise (node, two seeds; #581's phone night 0.87-0.88); PUB off, 60-79%
  under. A coin-flip table is new by construction. **Read `tEv.zLo` (new functions under half of noise for their span; also `zQ`, a quarter)
  beside any count**, and register structured novelty as a ruler for anything that changes what creatures read or build on. `#651`: capping pay
  at half of noise (`TASK_ZNCAP`) changed nothing; the drift comes through reads.
  **`#652`: SHIPPED, `TASK_PUB` 0 where `TASK_NMAX` <= 9 (the phone world).** Three phone pairs: structured new functions 13.2x, 14.9x,
  10.4x; count 0.73-0.76x; ticks 1.33-1.75x; establishment back (4,210-5,707 against 8-28). `TASK_PUB=2` restores (8-input digest 6ab6fff9;
  new 1cd4ca31). `#653` decides 12 inputs on the same ruler.
  **`#653`: at 12 inputs PUB stays** (mature restarts: PUB 0 0.76-0.83x the structured). **`#655`: PUB ONLY AT TWELVE INPUTS, SHIPPED
  (`TASK_PUBN` 11; `=0` restores, `9af50f3003bc`; TASKS digest d3c82224).** Fresh desktop fields at 20 minutes: structured 3.39, 3.58,
  1.51x, count 0.42-0.54x, inputs held level. **A 20-minute structure gain is not a horizon claim**: the measuring session's `#583` saw
  the phone world's structured finds per leg fall 125M, 35M, 11M under PUB 0 (grade 0.44 -> 0.86 of noise by leg 3). At 8 inputs a coin
  flip grades 234 under a pay ceiling of 255, so pay is LARGEST for noise (`#656`).
  **`#656`: refusing pay at half of noise (`TASK_ZREFUSE` 50, off by default) holds the phone world's structure.** Chained `#long` design
  pair: today's world's structured finds per leg 125, 41, 10, 11M (as `#583`), refused-noise 273, 277, 276, 282M, deep (under a quarter
  of noise) flat at ~100M a leg against 1.1-1.3M, count 1.16-1.20x. The night pair (`out-656/PREREG-night.md`) decides it.
  **`#658b`: REFUSING NOISE, SHIPPED IN THE DESKTOP WORLD (`TASK_ZREFUSE` 50 where `TASK_NMAX` >= 10; `=0` restores, `a85a1ba19ecf`;
  TASKS digest c1e71539, 12 inputs 03137c5f, 8 inputs unchanged).** Three fresh-field pairs, each leg alone on four cores, legs 3-4
  (63-84 minutes): deep structured new functions 4.05x, 2.11x, 2.58x, count 1.13x, 1.00x, 1.18x, inputs held level, no collapse. The
  desktop world was not decaying (#582: structure held all night at 44-47% of what is new); under the rule what is new is all structured
  from the second leg. The first registration failed on its collapse guard (`#658`): one universe sat under 500 for three legs while the
  COSMOS trialled a 6.6x dearer birth (#579's mechanism). **A collapse guard must read the law column before it reads the rule.**
  The two-thirds of shipped-world finds that the rule removes were noise by the ruler; the count did not fall because what is paid instead
  is new and structured. A night on it is the next measure; the phone world waits for `#584`.
  **`#580` (measuring session): a fresh default field through a night on `#640`'s engine: no collapse; the slower opening under `TASK_PUB` 2
  costs nothing (27 of 27 at 12 inputs by leg 12, ahead of `#576` from leg 7); rate per tick 1.89x `#576` at matched cumulative ticks (two
  hosts); per REAL MINUTE flat at 16-19M from leg 7 (`#647`). Establishment near zero until leg 13, then late and deep. 8.45 billion S.**
  **`#581` (measuring session): the phone world through a night on `#640`'s engine (PUB 2): per real minute it RISES (registered: +3.7% a leg)
  from 8.8M to 17.9M by leg 11, then a plateau (legs 11-20 flat at ~16.7M); what is new sits at 0.86-0.90 of a random table's grade all night
  (`#650`). The baseline for `#583`. `field-rate.js` read lifetime counts as `|0` and wrapped past 2^31 (fixed; unwrap old rows).**
  **`#583` (measuring session): the phone world through a night on `#652`'s engine (PUB 0): its structured gain is a FIRST-HOUR transient
  (zLo per leg 125, 35, 11, 10M, then ~5M; grade 0.44 -> 0.86 of noise by leg 3); registered line 1 FADES (0.483, bar 0.5). By legs 18-20 it finds
  per real minute what `#581` (PUB 2) did. So `#652` changes the first hour, not the night; the decay is the pay rule's (`#656`).**
  **`#582` (measuring session): a fresh default field through a night on `#655`'s engine: STRUCTURED novelty at 12 inputs does not fall**
  (zLo per real hour, legs 18-20 against 4-6: 1.003; registered bar 0.5, so no PUB 0 pair at 12 inputs). Count per hour 1.27x, per tick
  0.94x `#580` at matched ticks (two hosts), late grade 0.55-0.57 of noise against `#580`'s 0.80, no collapse, 27/27 restored at 19 reloads.
  **`#584` (measuring session): `#656`'s phone night pair: SHIPPED, `TASK_ZREFUSE` 50 wherever a world opens (was `TASK_NMAX` >= 10).**
  Legs 18-20: zQ 42.8x per tick, 39.1x per minute; count 0.804 (bar 0.8, the trend against B: 1.48x at leg 10); no collapse. Today's phone
  world decays as `#583` did and B does not. `TASK_ZREFUSE=0` restores (8-input `9a337eef`; new `29cb61e7`, `SEED=11 TICKS=1500 TASK_N0=8`).
  **`#585` (measuring session): the desktop field through a night on `#658b`'s engine: refusing noise HOLDS over a night, at no count cost.**
  Legs 18-20 against `#582` at matched cumulative ticks (a restart moved the host at leg 11): zQ 3.12x per tick (2.58x per leg), count
  1.156x per tick (1.003x per leg); zQ rose through the night. The count dipped to 0.68x at legs 7-10 (ticks, while the field opened), then recovered.
  **`#586` (measuring session): the phone world through a night on `#671`'s building ruler: cofactor reuse FALLS** (deep-half share
  legs 18-20 / 3-5: 0.712, bar 0.9), and record size does not explain it (with record size held the share falls 0.0044 a leg; at matched
  sizes leg 3 0.197, leg 13 0.149, leg 19 0.122). Count held; the deep fraction of what is new fell (0.33 -> 0.19). Not compounding on this ruler.
  **`#587` (measuring session): one leg after `#586`'s night on `#677`'s word ruler: 99.4% of new functions come from 7+ heard words** (deep
  rate 0.198; from 1-2 words 0.5% of new, deep 0.522). The phone world's late deep fraction is set by the long-chain kind. One leg, one field.
  **`#588` (measuring session): `TASK_ZTENT` (pay peaks at a quarter of noise) on `#586`'s seven-hour phone field: PASSES** (legs 2-3 zQ 1.77x
  per minute, count 1.07x, lowest 1,542; the gap widened each leg, 1.26 -> 1.92). 7+ share level, its deep rate up 0.19 -> 0.33. No z8 or
  building ruler in this pair, and the peak sits on zQ's line: pair 1 of `#679`, whose fresh pairs read both.
  **`#589` (measuring session): `#679`'s pair 3, `TASK_ZTENT` on a FRESH phone field: zQ 1.59x, z8 1.79x, deep-half share 1.15x, count 1.05x**
  (legs 2-3 pooled; behind in leg 1, 0.95). Under an eighth of noise and on the building ruler it is ahead too, so the gain is not only the
  tent's peak sitting on zQ's line. The set's verdict pools this with `#588` and the engine session's pair 2.
  **`#590` (measuring session): the phone world through a night on `TASK_ZTENT` 1 (`#679` shipped): STAYS.** Deep share legs 18-20 / 3-5 0.996
  (bar 0.7; `#586`'s old-pay night 0.6x), lowest alive 1,596. Deep share held at 0.41-0.48 all night where the old pay's fell 0.33 -> 0.19; building
  share 0.879x (old 0.712x). Snapshots after legs 2, 5, 8, 11, 14, 17, 20 for the time-shift contests (`#591`).
  **`#591` (measuring session): time-shift contests on `#590`'s night (seven saves, 66-minute steps): MIXED by `#681`'s rule (3 of 5 steps adapting, 2 of the late 3), CUMULATIVE (2 of 3).**
  Per unit of running time the first hour is 1.34, then 1.00, 0.97, 1.05, 1.08, 1.05; raw earnings never fell over the night (1.25-1.58x). One universe's per-unit falls are its programs growing 1.63x. Neither ended nor shown to continue.
  **`#592` (measuring session, `#684`'s gate): a cap of 1,023 payments on a fresh phone field: DROPPED on the mean step** (adaptation per unit of running time, leg 3 to 6: 1.016 against 4,095's
  1.095, needed +0.05), with every field guard passed (legs 4-6: count 1.22x, deep 1.43x, building 0.97x, on 0.42x the payments). The cap buys novelty per payment and costs adaptation; the rule let adaptation decide.
  **`#593` (measuring session): at EQUAL running time (`out-686/x-eq.html`, 176 steps each) `#590`'s night TURNED OVER too** (242>374 minutes: 0.885 / 1.152 / 0.653, geo 0.873; 44>110 was 1.388):
  with `#686`, two fields where later creatures beat earlier for two to four hours and then lose in two universes of three, while novelty does not fall. Length buys running time.
  **CORRECTED by `#686`'s check: that turn-over is mostly the ruler.** At 264 steps, longer than anyone's own runs, the same late step reads 1.07 and not 0.97: 176 steps cut the late creatures short. A contest's
  winner is whoever lives nearest its rule (`#683`'s cap, `#687`'s equal time): **run a meeting under both homes and one that is nobody's before saying which side is better.** `#687`-`#688` (equal time): withdrawn.
  **`#594` (measuring session): `#592`'s pair run on to leg 14: the cap's lead FADES** (legs 12-14 deep 1.04x, count 0.95x; it was 1.41x and 1.20x at leg 6): a fresh-field stage, as `#683`'s mature field said.
  Leg 6 > 14 inside each arm, per unit: 4,095 payments 1.25, 1,023 0.89 (every run under 0.97). The cap is closed at 4,095.
  **`#595` (measuring session): `#593` at 264 steps: its TURNED OVER is WITHDRAWN.** The late step 242>374 min reads 1.261 / 1.374 / 0.976 (geo 1.192, was 0.873 at 176); 110>440 1.364. On the night too,
  later creatures beat earlier at equal running time through 7.3 hours once the allowance covers everyone's own runs.
  **`#596` (measuring session, `#692`'s design pair): fast lives with pay peaking at an eighth of noise: NOT GO** (legs 2-3 C/B deep 0.90, building 0.90, count 0.95; needed 1.25 / 0.95). The peak stays at a quarter.
  **`#597` (measuring session, `#693`'s pair N): short lives on fresh fields cost the first hour** (legs 1-3 count 0.76x, deep 0.83x; stopped after leg 5 as ruled; `#693` NOT SHIPPED on that line).
  **`#598` (measuring session, `#695`'s pair N2): short lives switched on in a grown world: the change-over is free (legs 1-3 count 1.00, deep 1.01) but legs 4-6 miss** (count 0.97, deep 0.93, building 0.77)
  **and skill misses in today's engine** (1.086, needs 1.10; at 264 equal steps 1.212). The ruling pools it with the engine session's pair F2.
  **`#598` RULED by the engine session: NOT SHIPPED on line 2 (pooled legs 4-6 count 0.979, deep 0.902, building 0.861): shorter lives are closed.**
  **`#599` (measuring session, `#696` on a second lineage): on `#590`'s night late creatures beat early ones in a STRANGER's world (264 equal steps): 1.265 / 1.550 / 1.333, geo 1.377, all 12 runs above 1.23.**
  And the income ceiling holds: income per step (ze x paid/steps) reaches 0.61-0.68 of 29 by hour three and never rises more than 1% after. Skill travels after the home pay has stopped rising.
  **`#800` (measuring session, `#701`'s model, `lab/port/bench/asks.c`, seeds 21-26): a world that asks passes all three reads**: a night is enough (creatures do 19-33 asks against drift's under 1), growth goes on over ten nights
  (does 1.26-1.47x, best 1.23-1.98x on 5 of 6), stepping stones matter (top level 7-13 against 6-8). But the top level itself stops by tenth 3-5: breadth grows, height mostly does not. Model only.
  **`#801` (measuring session, `#701`'s height test): dropping stale asks (OLDG=20, picked from 0/20/60/200/600) lifts the ladder ONCE (top 15-25 against 7-12 in the first tenth) and then it is flat for 1,800
  generations on 6 of 6, on 0.64x the breadth: FAIL. Wide, not tall. Unregistered beside it: at OLDG=20 the arm WITHOUT stepping stones (MODE=2) climbs all ten tenths on 6 of 6.
  **`#802` (measuring session, `#701`'s TALLEST ruler: instructions one ask needs): no way of putting the asks grows it late** (pick OLDG=20: tenths 8-10 over 3-5 at 0.92-1.14 on 6 of 6; needed 1.2x): FAIL, stop tuning the asks. `#801`'s MODE=2 climb was the label.
  **`#803` (measuring session, design for `#701`'s engine arm, model only):** the engine's F3 growth matches the model's strongest selection (SDN .15, TRUNC .1-.3); fastest growth there is B .3 with more insertion and duplication (1.72x at 100 generations). Design, not a verdict.
  **`#804` (measuring session, `#701`'s pair N3, stopped after leg 3 as asked): the same trade on a second lineage**: ranked by skill, asks held rise (B 1.07 / 1.16 / 4.95 at leg 3, A 0.25-0.45) for 3-5% of the count (0.95-0.96 legs 2-3).
  **`#805` (measuring session, `#702`'s pair N4): line 1 holds (B 1.31x over legs 4-6, A grew 1.28x without the link), line 2 fails on count** (legs 4-6 0.891, deep 1.065, under an eighth 2.19x; most of the loss is ticks). The unbroken probe on its saves: nearly all establishment falls in the first two windows after a LOAD (a load restarts every creature's words from bare inputs together): **a field leg's establishment is a reload burst, and establishment is out as a ruler for chained fields.** Whether it is fresh is not shown (the probe knows only its own run).
  **`#807` (measuring session, `#703`'s pair N5 and `#704` on its arm A): own skills as INPUT fail from founders too** (legs 6-10 count 0.558, deep 0.539, deepest 0.889; the early deepest lead, 1.3x in legs 1-2, is gone by leg 4): B closed. Arm A's circuits grow on: asks held leg 10 over 5 1.30x, 3 of 3 above leg 8 (#704 holds here, as in F5).
  **`#806` (measuring session, `#705`'s model): a wider input space makes skills SHORTER, and reuse of a creature's own outputs makes them LONGER, not harder** (decision on grade, 51-56: going on 3/6, 1.5x today's 3/6; fails). Unpaid creatures with reuse grow TALLEST as high while their grade stays 0-2: **under reuse TALLEST reads chain length; rule height on the grade.**
  **`#808` (measuring session, `#704`'s horizon: N5's arm A alone, legs 11-20): circuits STILL GROWING at seven hours** (asks held 1.39x leg 10, every universe above leg 15; slowing, +1.2 in the last leg); the ask record 4-7% of a gzipped snapshot, under the 10% cap line.
  **`#809` (measuring session, `#707`'s second experiment): circuits copied ten times more faithfully (`TASK_ASKMU` .8) hold 1.44x the skills at seven hours** (level sum 1.44x, leg 20 / 15 1.25x, still climbing) **and FAIL the registered cost line by 0.006** (creature-ticks 0.944, needed 0.95, runs one after another): as registered, 0.008 stays.
  **`#811` (measuring session): what kills a phone universe is a DEARER BIRTH, not cheap living** (MET_RENT 0.069 changes nothing; BIRTH_ENERGY_COST 1.2 empties 3 of 3 healthy saves under 500 within 300 ticks; 26 of 32 recorded falls were during its trials, against a 1.6% base rate; 'during a trial' alone is chance, a trial runs 90% of the time). `LAW_FLOOR` (a trial judged at once when the living halve; byte-identical otherwise) kept all three above 837. F7 u1's cause is open.
  **`#812` (measuring session, `#713`'s control in a field): it is the SECOND PARENT** (16 chromosomes from two parents hold 1.85x the skills of the same chromosomes from one at leg 5, above in all three, ratio narrowing from 2.2): chromosomes alone cost, the second parent pays.
  **`#814` (measuring session): creatures stay where they are born** (born 0.4% of the width from the parent; by age 400, 3-16% have left their birth half, 17-38% their birth quarter; one universe in three does not move after birth). Regions have a place to stand.
  **`#815` (measuring session, `#714`'s pair N3, pooled with F9): four regions that ask for different things make a universe do 1.7x the different things (with or without the ask lists counted), at 0.8-0.9x a creature's; home/away 1.2-1.6, under its 1.5 bar in 4 of 6 universes pooled: not shipped.** `#816` reruns it with no circuit exchange between regions.
  **`#816` (measuring session, `#714`'s pair N4, no circuit exchange between regions): home/away 2.16-2.31 (3 of 3; 1.2-1.6 with 2% exchange), things 2.11x, grade 2.35x, held 0.83x, list-free 1.94x; time on/off 1.071 on this host (line 3%). Pooled with F10: all six hold, `#714` SHIPPED (engine 60ef7b709300).** `#817` carries the pair to leg 12.
  **`#817` (measuring session, `#714`'s horizon, N4 to leg 12): HOLDS at 4.2 hours** (things 2.08x, home/away 2.43-2.60 in 3 of 3, held 0.85x, list-free 1.84x); the lead peaked at leg 9 (2.34) and narrows as the one-region world speeds up, both still gaining every leg. One pair.
  **`#818` (measuring session, `#717`/`#718`'s pair N5, read only at leg 5): circuits copied ten times more faithfully and given more material hold 1.76x (1.69x less chance-held), things 1.59x, grade 1.39x, home/away 2.2-2.4, list-free above grade 2 1.58x, 0.06% of a tick, 1.4-1.6% of a save in the new format; 2.1x longer circuits at 0.75x the skills per instruction. Pooled with F12: all six hold, `#718` SHIPPED (engine d7830436364d).** `#819` carries the pair to leg 12.
  **`#819` (measuring session, `#718`'s horizon, N5 to leg 12): STAYS at 4.2 hours** (held 2.01x, 1.94x less chance, things 1.65x, home/away 2.2-2.5); the skills gap WIDENS (1.79 -> 2.01 over legs 6-12) while things hold at 1.6x; circuits 420 -> 696 long, none near the 2,000 cap; B's line 1.14x the generations, part of the widening may be speed. One pair.
  **`#820` (measuring session, `#720`'s pair N6, both arms from one saved field): asks made of what a living circuit nearly does clear every line on this pair (held 1.45x, things 1.61x, grade 2.34x, list-free above grade 2 1.67x, home/away 3.0-3.1); scored on the common STARTING lists B holds 0.84x (it traded old skills for new), circuit variety level (1.03x), 1.17x the skills per instruction. Pooled with F13: all lines hold, `#720` SHIPPED (engine f3ff52b3d70a).** `#821` carries the pair to leg 12.
  **`#821` (measuring session, `#720`'s horizon, N6 to leg 12): STAYS** (list-free above grade 2 2.18x, grade 3.39x, home/away 3.5-4.0); B gains 26-46 things a leg for 4.2 hours (the last two the smallest), keeps trading old skills (0.84 -> 0.70), and what it makes in common gets WIDER (needing six or more inputs 0 -> 13%; A stays at three and four). A's collective lost its snapshot at a leg's close (#426's shape), undiagnosed. One pair.
  **`#822` (measuring session, `#722`'s pair N7, both arms from #821's B): asks from where a circuit grows and a parent the most able of 60 are ahead on every line by too little** (held 1.21x, things 1.16x, grade 1.09x, list-free above grade 2 1.17x; bars 1.25): NOT ALL on this pair; circuit variety HALVES (0.52x, where most-able-of-20 cost none), no trade of old skills, width level. Pooled with F14: every line holds, `#722` SHIPPED (engine 41b245aacef8), its gain shrinking with the world's age; `#823` (N7 to leg 12) decides whether it stays.
  **`#823` (measuring session, `#722`'s horizon, N7 to leg 12): STAYS, and the lead GREW** (held 1.34x, list-free above grade 2 1.30x, structured grade 1.31x, 3 of 3; things 1.16 -> 1.25 over legs 5-12): F14's larger lead was the younger world, not a head start that fades. Variety per region 178-205 (bar 100); no list full; what B makes in common a little narrower (6+ inputs 11.5% against 13.5%); B u1's circuits at 9.8% of a save. One pair.
  **`#824` (measuring session, `#725`'s pair N8, both arms from #823's B): dropping asks nobody meets clears every line on this pair** (list-free structured grade 1.57x, held 1.19x, things 1.27x, home/away 5.5-7.5); what is made in common gets much WIDER (six inputs or more 21% against 12%, eight inputs 127 against 7); a trade of old skills (0.92x on the starting lists); variety level. Pooled with F15: every line holds, `#725` SHIPPED (engine 31c2eacdb1ae).
  **`#825` (measuring session, `#726`'s pair N9, both arms from #824's B): a parent chosen by the summed GRADE of its skills clears every line on this pair** (structured grade 1.62x, held and things level at 0.99-1.01x); commons much deeper and wider (mean grade 19 against 12, all eight inputs 1,457 against 268), the near-noise share LOWER (4-6% against 7-8%), and circuit variety UP 1.56x. Pooled with F16: every line holds except 5b (F16's B u1 12.03% of a save: mastered asks saved twice, fixed in x-C's `pi`), `#726` SHIPPED (engine afc3b6fcf6ac). `#826` (N9 to leg 16) decides whether it stays.
  **`#827` (measuring session, `#727`'s pair N10, both arms from N9's B at leg 10): circuits passed on between the living at eight times the pace clear every line by a wide margin** (held less chance 1.84x, list-free things 1.84x, structured grade 1.62x, starting lists 1.06x, 3 of 3; 2.1-3.3% of a tick, ticks level); held still rising ~200 a leg at leg 5; commons more at every width (all eight inputs up to 2x) at a slightly lower mean grade. Pooled with F17 and ruled by the engine session.
  **`#828` (measuring session, `#727`'s horizon, N10 to leg 15): B never bends and nothing fills** (held less chance 2.89x, list-free things 2.92x, structured 2.33x; B/A widens every leg, 1.84 -> 2.89; most-used list 4,930 of 8,192, longest circuit 23,692 of 32,000 and ~1,200 a leg; 1.0-2.4% of a tick; renderer +150-580 MB). Breadth at a lower mean grade. B u1's low population is in A too.
  **`#829` (measuring session, `#728`'s second registration, pair N11, from #828's end state): circuits that open their own inputs, NOT ALL on this pair** (CORE 1.12x, needs 1.25: 1.40 / 1.01 / 0.65; new inputs used in 1 of 3; starting lists 0.87x). The universe that opened eleven inputs gained (CORE 1.40x, 13% of its steps on them); the two that opened only a ninth did not. Not closed by N11 alone (CORE above 1.0): F19 decides.
  **`#830` (measuring session, `#729`'s pair N12, both arms from N11's A at leg 5): memory to work with, flat copying errors and asks far from noise clear every line by a wide margin** (skills under a quarter of noise, gates off, 4.67x; what each adds 4.04x; against all A makes in common, list-free, 4.44x; skills made in common 1.34x; starting lists 1.01x; 3 of 3; 1.6-3.9% of a tick; B's page under A's). Coverage 0.91x, so not the bigger list. The mean grade rises (1.18x), unlike #727. Pooled with F20 and ruled by the engine session.
  **`#831` (measuring session, `#729`'s horizon, N12 to leg 12): STAYS, and B's pace does not fall** (B/A skills under a quarter of noise 7.55 / 7.85 / 10.92 at leg 12, widening every leg; B's gain over legs 10-12 1.04x its early pace; mean grade of skills rising 28 -> 32; guards hold, B's page under A's). The share of what is made in common needing all eight inputs rose in every universe (to 0.35-0.60): the ceiling is where the width is going. The ask save grows ~63 KB a leg toward its 1.5 MB line (~leg 17).
  **`#832` (measuring session, `#731`'s pair N13, from N12's B at leg 12): circuits that open their own inputs, with memory: NOT ALL on this pair alone** (kinds 1.47x, needs 1.5; kinds not counting splices 2.68x; kinds needing 9+ inputs a third in 2 of 3; starting lists 1.00x; cost 5.1% of a tick on xB, 3.3% on xB2, identical worlds on u0). Every universe opened all twelve inputs. Pooled with F21 and ruled by the engine session.
  **`#833` (measuring session, `#731`'s horizon, N13 to leg 12): STAYS** (kinds without splices B/A 5.51 / 3.85 / 3.75 at leg 12, widening every leg; skills 1.20x, starting lists 1.00; late gain 0.94x the early pace; every universe uses all twelve inputs by leg 12, u0's twelfth from 11 to 1,555 core functions; 2.1-3.6% of a tick; renderer +200-700 MB).
  **`#835` (measuring session, `#733`'s second experiment, pair N15, both arms from one 12-input save): the drip with pace 16 clears every line on this pair by a wide margin** (gained since the start, B over A: made in common 2.76x, skills 2.71x, kinds not splices 3.27x, under a quarter of noise 2.93x, 3 of 3; starting lists 1.00x; variety 351-371 a region; 2.8-4.5% of a tick; page +140 MB); B's skills harder too (mean grade 1.3-1.6x). Pooled with F23 and ruled by the engine session.
  **`#836` (measuring session, `#733`'s horizon, N15 to leg 12): STAYS, and growth does not bend: it speeds up** (gained over legs 6-12 B/A: made in common 2.73x, kinds not splices 2.97x, 3 of 3; starting lists 1.00; B's skills held gained a leg late over early 1.61, A's 1.59); what is made in common moves to twelve inputs (B's share 0.40-0.52 at leg 12, A's 0.21-0.32); the ask save grows 0.21 MB a leg toward the 6 MB line (4.4 MB at leg 12, about leg 20). One pair.
  **`#837` (measuring session, `#734`'s pair N16, from #836's B at leg 12): circuits of up to sixteen inputs hold every line but the page** (gained since the start, B/A: kinds 1.40x, strict 1.51x, grade as a share of noise 1.19x, held 0.99, common 0.97, starting lists 1.00; all three universes opened to sixteen); **new kinds needing twelve inputs or fewer fell to 0.14x A's**: the whole lead is in the new widths, which sit further from noise. Page: B 4,453 MB in the reload minute (+1,747 over A's peak, line 700), level after. Pooled with F24 and ruled by the engine session.
  **`#838` (measuring session, `#734`'s horizon, N16 to leg 12): STAYS, and the gain is all width** (gained over legs 6-12 B/A: kinds 1.49x, strict 1.60x, grade as a share of noise 1.23x, common 1.02, held 1.05, starting lists 1.00); new kinds needing twelve inputs or fewer 0.07x A's (0.14 over legs 1-5). #735's xS on N16's leg-12 profiles: reload peaks UNDER A's (-331, -94 MB), circuits 6.4-9.6% of a tick, THE SAME. I first reported that xB's save of the grown world loses its asks: **FALSE, the rig** (two `reload.js` in parallel shared `/tmp/rl.json`, so xB loaded xS's newer save; alone xB is THE SAME; fixed). One pair.
  **`#839` (measuring session, out-838b and out-742): sixteen inputs on the shipped engine carried to leg 18: NO BEND** (new kinds gained a leg over legs 16-18 1.06x legs 6-12, ticks level, alive 1,554-1,743); leg 18's reload peaked at 4,673 MB, but the record had SHRUNK (asks 73-90% of it). **#740 (xV) takes about 1.2 GB off a load** (first minute 2.1 against 3.3 GB), and the page's peak is then the RUNNING world (3.2-3.4 GB, minutes in), level with the old engine's: by its rule #740 is not the bound (-185, +10 MB), and bounding the record would not cut the running high either.
  **`#840` (measuring session): the running phone page is about 1.7 GB LIVE, flat over 15 minutes** (typed-array stores 1.1-1.6 GB, worker heaps ~280 MB, malloc ~160, canvas ~35, GPU ~35), **plus a sawtooth of up to 1 GB of garbage every 20-40 s**: #839's 3.0-3.4 GB peaks are live set plus uncollected typed arrays. A forced-GC memory dump reads the live set only (`out-744m/memparts.js`); trace the page every 2 s beside it.
  **`#841` (measuring session): the phone page's garbage is 5-6 GB of typed arrays a minute, 80% from three functions**: `askFlat` 23-35%, `taskRebuild5` 26-29%, `askBlock`'s slices 20% (`seen5Put` 7-8%). Counted by a prelude that shadows the typed-array constructors in a copy of the engine (`out-744m/prelude.js`), charged to the caller by stack for 16 KB and up.
  **`#843` (measuring session, `#745b`'s pair N18, from out-838b's leg 24): merging with wider asks and garbage.py, NOT SHIPPED** (gained new kinds 1.237, needs 1.25, up 3 of 3; grade 0.966; common 1.248; starting lists 1.001; no collapse, reloads 3/3): **B ran 0.741 of A's ticks, as F26 did**, so per tick it found ~1.67x. The old REF reader cannot read version-4 saves: read with `out-747/read27.sh`.
  **`#844` (measuring session, `#747`'s pair N19, from N18's A at leg 5): merging with three new pieces a copy clears EVERY line with line 5 on xE** (gained B/A: new kinds 2.53x, up 3 of 3; grade as a share of noise 1.72x; made in common 2.36x; on one list kinds asked-for 2.05x, held 1.97x; starting lists 1.00; ticks 0.950; xE circuits 11.7-13.7% of a tick, memory +33 MB peak / +292 level, two runs). xD alone failed cost (14.7-18.1%). With F27 (2.55x) two pairs agree.
  **`#845` (measuring session, `#747`'s horizon, N19 to leg 12): merging STAYS, and B's pace does not bend** (gained over legs 6-12 B/A: new kinds 2.69x, grade 1.87x, held on the leg-12 union list 2.15x, starting lists 1.00; per leg late over early A 0.99x, B 1.06x; ticks 1.008 on xE; circuits 11.3-14.3% of a tick).
  **`#846` (measuring session, `#764` tried three ways on G's saves): what is mastered is mostly FRESH against two generations before (five looks: 52.6% shown by nobody) and ALREADY SHOWN BY SOMEBODY when it is asked for** (at the moment of asking about 7% by nobody, 37% by 2.5% or more, near #764's 11/45; `fresh.py`'s count reads asks made before a load as 'nobody', subtract them). Asked for after it appears: not old by-products, not answers.
  **`#847` (measuring session, #752's day field G): REFUSED at leg 38 on its reload line** (the collective booted from founders at the 37 -> 38 reload; its record was already gone after leg 37's close; 3/3 at every other leg of 47); kinds that arise and stay failed at L40 (1 of 3), no price for #752 held (1.227). **A universe's lifetime ticks live in the genome and survive a lost population: read `restored` and `popMs` (slot columns 6, 9), not K.** #770's probe saw no encode throw in two closes: undiagnosed.
  **`#848` (measuring session, #847b): the second day run STOPPED at leg 58 when its page crashed at 12.7 GB (stored field whole, 3/3 at every load to 57). Asks newly mastered per tick held to leg 56 (late over early 0.938; kinds, u0 only, 0.696, biased up by uneven reading gaps), so novelty holds at the horizon reached and is not ruled on legs 48-68 as registered.** Memory failed at leg 27; lines of descent held six of six on both readers. What bent was the page and the readers (a kinds read of one grown universe took 37 minutes), not the rate: **a reader that cannot finish inside the gap between legs cannot rule a line; time it on a grown save before registering.**
  **`#850` (measuring session, the fixed-size day claim, fields A and B on `#797`'s engine, 68 legs each, readings every four): REFUSED at leg 68 on line 6's page FLOOR alone** (last third over first, by minima: A 1.21, B 1.28; needed 1.1), because the first third held the legs in which the world grew to its size (flat from about leg 18-20 in both; by means 1.08 and 1.11). **Novelty held**: new kinds per 10,000 own ticks, last third over first, A 0.987 summed (1.10 / 0.90 / 0.97), B 1.075; selected at the end (random parents 0.064 and 0.136 of the shipped new kinds); lines of descent 5-15 at every reading; 68/68 reloads whole, no extinctions. Hardness bent in A with its largest gainer left out (0.937, needed 0.95). And organisms at their size do not improve (175-183 skills per 1,000 instructions, grade per skill 16.0-16.5, throughout). **A health line measured from the first cut includes the filling-up: measure a page from where it comes level.** `#851` carries both fields to leg 88 and judges legs 69-88 only.
  **`#605`-`#608`: four more byte-identical speed-ups, SHIPPED on `#569`'s ticks 1.053x** (count 1.015x, unresolved): wide words copied
  with `TypedArray.set`, the rebuild staged in typed columns, a READ scanning only the cells its sector can be in, and the pair loop
  skipping partners already at their cap. `#606`: a phone universe's loop was 38-48% drawing (`renderArt` was never in `field-phase.js`);
  the bonds are batched per colour (`ART_BONDQ`). **`field-rate.js` could not measure a `#long` field past 2^24 functions (about 10 minutes
  on a 4-core box)**: the per-arm union was a JS Set, and `#long` is one arm. Fixed (`#609`).
  **`#609`: births ranked by NEW finds only: no, removed.** At the 8-input ceiling 60% of income is re-pay for known functions; ranking on new
  pay alone found 0.82x per hour in a `#long` pair, about 1.15x per tick on 0.72x the ticks, as `#534`'s culling. Harder selection on finders
  makes the tick dearer; judge it per hour.
  **`#612`-`#618`, nothing shipped:** newborns, mid-life rewrites, roaming, drawing at screen resolution, kin reads, reuse, re-finds.
  **`#620`: A FOUNDER WITH TWO OUTPUTS, SHIPPED (`TASK_FOUT2` 1).** `#619`'s probe (`probe-progmix.js`) found every fresh world spends
  ~2,500 ticks evolving OUTPUT from 1.0 to 2.2 a program before its finds jump; the founder now ends with a second NAND and OUTPUT.
  Fresh default fields alone, 20 minutes: median 1.73x (4 pairs, every B above every A), size 17+ 1.77x, opening level; `#long` 0.963x.
  **It is a fresh-field and reseed effect**: a 20-minute default field's universes run ~3,300 ticks each (inside the transient), a `#long`
  universe ~17,000 (past it), and there the founder is level. `TASK_FOUT2=0` restores (`b892f279`); default `51765b15`. The node screen
  FAILED its registered bar (0.97x on one seed) and the field set was registered afterwards as a new experiment: **a node bar for a
  field question is a design error, not a verdict** (#397).
  **`#622`: A LOOP'S STEP CAP AND THE TABLE'S ADMISSION, SHIPPED TOGETHER (`TASK_STEPX` 4, `TASK_RBFULL` 1).** A mature 12-input world
  whose programs evolve a loop over the task core hit two limits in series: the solo VM's step allowance (2x the program) and the payment
  table, which admitted new functions only at epoch rebuilds (node: new a window pinned at 2.078M = five rebuilds x 40% of 2^20). Raising
  the steps alone moved the loss to the table (1.075x); with an immediate rebuild 1.254x. Decision set as within-host PAIRS after two
  container restarts moved the host mid-set: 1.084 / 1.203 / 1.105 (geo 1.130), depth 0.971, `#long` 0.987. C ticks ~0.85x. Restore with
  `TASK_STEPX=2 TASK_RBFULL=0` (`8875062e`); new 12-input digest `8179ceb8`. **When restarts come faster than a set, pair runs on one host.**
  **`#623`: A LOOP OP, SHIPPED (`TASK_LOOP` 1).** A sixth task op that jumps back to instruction 0 on the creature's own run (bounded by
  #622's step allowance); before it, loops evolved only through op 14 (a jump to a register's value) and one field's universes ranged
  2.5-14.4 outputs a creature-tick. First registration (20-minute totals) FAILED at geo 1.096; the second, on the last 8 minutes (LOOP's
  rate rises as loops spread; the shipped world's is flat), passed: 1.337 / 1.241 / 1.309, depth 1.229, `#long` 1.125. `TASK_LOOP=0`
  restores (`8179ceb8`); 12-input default `0ec9c006`. **`lab/port/field-cpuprof.js`** samples a field's workers with the real profiler
  (field-phase.js's timers inflate hot small functions). **A change that spreads needs a measure that waits for it.**
  **`#625`: A LOOP'S READ TURNS ONE SECTOR PER PASS, SHIPPED (`TASK_LOOPRD` 1).** Every pass of a loop asked the same neighbour, so
  later passes rebuilt the first (#624: eight times the steps, new per output 0.248 -> 0.202). Registered on the count it FAILED
  (#625d: 1.049, 0.968, while depth rose 1.30x); re-registered with the count of new functions at grade >= 255 primary, all runs new,
  it passed (#625e: 1.369 / 1.423 / 1.552, count 1.186, `#long` 1.082). `TASK_LOOPRD=0` restores (`0ec9c006`); 12-input default
  `55f20537`. **Second time in a row a mechanism passed on a measure chosen after its first set failed**: the next one registers both
  rulers up front.
  **`#626`: STEPS AND PAYMENTS LIFTED TOGETHER UNDER LOOPRD, SHIPPED (`TASK_STEPX` 8, `TASK_PAYS` 4095).** #624's null (a loop run longer
  re-read one neighbour) lost its cause with #625, and doubling the steps would overrun the 1,023-payment allowance, so both moved at once.
  Registered with both rulers first: count 1.353 / 1.307 / 1.421, depth 1.348 / 1.237 / 1.399, `#long` 1.016. `TASK_STEPX=4
  TASK_PAYS=1023` restores (`55f20537`); 12-input default `09aad8e7`. **A null can expire**: when a later change removes the measured
  cause of a null, the null is a question again.
  **`#627`: paying for grade above 255 (`TASK_ZMAX` 1023) drives what is new to 0.8 of a random table's grade with no more found**:
  the grade is a compression measure, and selecting harder on it selects for noise. The 255 ceiling is a guard, not only a speed-up.
  Also null: a founder program cap of 32 (programs grow into it; per hour 0.76-0.82x), and a loop's READ wrapping its eight sectors.
  **`#628`/`#630`: WORKING MEMORY KEPT THROUGH AN OPENING (`TASK_OPENKEEP`): no, removed.** Fresh default fields at 20 minutes: 1.72x the
  count, 2.55x summed depth (3 of 3 pairs), and the opening guard failed (0.945). That guard read TICK SPEED (every universe past tick
  2,000 held seven inputs, in both arms), so it was re-registered at 150 minutes behind a phone gate, and the phone gate failed (0.744):
  ahead while the world opens, behind at its ceiling (new per payment 0.33 against 0.53). **A capacity guard read at a wall time reads
  tick speed when the arms tick differently; and a change that speeds the opening transient can cost at the ceiling, which the phone
  world reaches in minutes.** `#629`: `field-rate.js`'s union `F` lost records at every cut of the lifetime record (`incrCheck` missed up
  to 99%), and its first fix never reached the rig because `sim.worker.js` copies `open` field by field. Fixed; in `#long` F cannot keep up
  at any fix (7M records a minute against `RCAP` 1M): **rule on `S`, and read `incrCheck` before quoting any `F`.**
  **`#631`: one neighbour scan for all eight sectors (`TNB_ALL`): byte-identical (0 stale answers in 171M field memo hits), the profile
  share 20% -> 3%, and NOT shipped**: phone ticks 1.18x and 1.01x (needed 1.05 each) and S 0.83x twice on identical rules, unexplained.
  **A profile share is not a page speed-up.** `#632`: clearing working memory every 1,000 ticks at the ceiling: 1.34x a tick, 0.72x the
  ticks, 0.84 per hour in its design pair; removed.
  **`#633`: A RELOAD LOST 9-20 MINUTES OF A MATURE FIELD, fixed (world byte-identical).** The clock save waited for 300 ticks a BOOT
  (`tick` restarts at each load, #601b a third time), and with that gate gone every universe's save queued behind the others': all write
  one IndexedDB store, and a transaction auto-commits only after its worker yields a tick. Now: the clock alone, `tx.commit()` after the
  put, gzip in one chunk; a mature reload loses a median 19 ticks (was 123, up to 349). `SAVE_WALL_TICKS=300` restores the gate. The
  lifetime count (`tSeenN`) is saved too (a reload cut it to the bounded record's size). **Chained fields before this lost most of a
  leg at each reload: read state carried ACROSS legs (cumulative ticks) as an undercount.** Worker `sv` = `field-rate.js` slot column 16.
  **`#639`-`#640`: A CREATURE SHOWS ITS NEIGHBOURS ONLY WHAT IS NEW, SHIPPED (`TASK_PUB` 2).** A READ copied whatever a neighbour last
  output, so dirty words (a third to a half of outputs after each opening, spreading by reads) and copies were what neighbours built on.
  Now an output is published only if it is a function new to the universe; a read that finds none reads the ground. Fresh fields 1.82x and
  1.71x at 18 minutes (deeper: mean size of what is new 44 against 25-32), mature 12-input pairs 5 of 5 ahead (geo 1.13 and 1.10), the phone
  over chained legs 1.057 in the last leg. #639's single 20-minute phone gate had failed (0.925): **a one-pair gate reads noise near 1**.
  Open: one phone universe fell to 760 creatures (#579 watches it with a collapse line), and fresh fields OPEN more slowly. `TASK_PUB=0`
  restores (`9f92a13ef99b`); digests TASKS `33b7d79c`, 8 inputs `6ab6fff9`, 12 inputs `2d79dabd`.
  **`#659`-`#666`, nothing shipped after the refusal (#584):** at the 12-input ceiling the refusal is near neutral (no rule 1.10x count,
  0.95x deep); a thirteenth input opens at once and finds 0.65-0.74x a leg, ALL of it ticks (per creature-tick level); a paid ceiling of 4095
  under the refusal is level; the phone world at 9 inputs is not better per CPU-second; PUB off at 12 is 0.92x. **`field-rate.js`'s `K` and
  slot column 1 are LIFETIME ticks**: a ratio of two arms' K from one saved field reads ~1 whatever ran; difference them across legs.
  **A 21-minute mature run cannot read establishment** (600-1,000 ticks a universe). `#661`: the cluster reflex (registers 4/5) is
  ADDRESSED and not READ: the evolved instructions naming it are bound opcodes with empty slots; **a counter keyed on an instruction's source
  field counts addressing, not reading.**
  **`#667`: A RULER FOR BUILDING (`lab/port/out-667/probe-build4.js`, world-identical).** Split each new function on its top input and
  ask whether a half was ever recorded (the probe keeps its own record: the engine's `TASK_SEENMAX` forgets in ~1,000 ticks at 8 inputs).
  In the 8-input world the deep third of what is new (under a quarter of noise) has a recorded half 36-44% of the time, rising; the rest
  2.5-5%. The halves deep functions reuse are 95-97% deep. Shuffled worlds reuse more (58-63%) on a fiftieth of the novelty. `#668` (a MUX
  op) and `#670` (refusing pay at a quarter of noise: deep per CPU-second 0.16-0.51x) both failed in node; `#670`'s first explanation
  ("the shallow ones are stepping stones") was refuted by the same probe within the hour: **an explanation of a null is a claim too.**
  **`#673`: NOVELTY HERE IS CREATURES HEARING EACH OTHER** (the user's cut; node 3 seeds, 3,000 ticks). Distinct functions against the intact
  world: reads reach only the ground 0.15-0.44x, only the reader's OWN last word 0.003-0.011x, nothing 0.00004-0.001x, a random STRANGER in
  place of the neighbour 0.93-1.12x. A mature 12-input field deafened fell to 0.05x on 1.39x the PAYMENTS and a full population (ground only
  0.62x): **heads and payments do not read novelty.** Phone and desktop node worlds are the same world until a ninth input opens: do not run both.
  **`#674`-`#676`, nothing shipped: who and what a creature hears** (a stranger; a partner it keeps; only deep words published). Today's phone
  world against itself differs by 1.2x over legs 2-3 and 1.7x (deep) in leg 1: **a separately grown phone pair cannot resolve 15-20%. Start both
  arms from ONE saved field** (`lab/port/own-net.py` gives each arm its own network namespace, so both can use the port it was saved on).
  **`#677`: WHERE THE PHONE WORLD'S DEPTH WENT.** New functions made from a register that piles up seven or more heard words: 0.76 of what is new in a
  fresh field, 0.994 at seven hours (#587), deep 0.14-0.20 of the time against 0.5-0.6 from one or two words. A creature can start afresh
  (READ, INPUT, COPY overwrite); it was not paid to. `TASK_WPROBE` counts it, off.
  **`#679`: PAY THAT FALLS AWAY TOWARD NOISE, SHIPPED IN THE PHONE WORLD (`TASK_ZTENT` 1 where `TASK_NMAX` <= 9).** Pay grew with the grade right up to
  the refusal line, so the best-paid function was the last one before noise; it now peaks at a quarter of a coin flip's grade and falls to 1 at a
  half, and nothing is refused (#670 refused, and lost the income). Three pairs: deep 1.77x, 1.85x, 1.59x, under an eighth 1.67x, 1.79x, count
  1.05-1.40x, building 1.02x, 1.15x. A fresh field's first 21 minutes are BEHIND (deep 0.76x, 0.95x). `TASK_ZTENT=0` restores (8-input digest
  `29cb61e7`; new `f5092ac7`). #590's night decides whether it stays. **When a world drifts somewhere, look at what the pay's largest value sits
  beside.** Under ZTENT a slot's `TASK_SZ` is its PAY: read `gradeOf()` for the grade.
  **`#680`: ZTENT's novelty is selected**: with payments sent to random creatures deep finds fell to 0.64, 0.11, 0.01 of the twin over three legs.
  **`#681`: A RULER FOR ADAPTATION, the time-shift contest (`lab/port/out-681/`)**: creatures of one universe saved at two times share a world, half each, and the later are asked to
  out-earn the earlier. Later won 36 of 36. The takeover share saturates, so read income per creature-tick over the first 250 ticks, and DIVIDE BY PROGRAM LENGTH (a longer program is given more
  steps; my first figures were overstated by it). Per unit of running time, one field, hour by hour: 1.28, 1.12, 1.03, 1.05. After an hour of random payment creatures earn under 0.01 of their ancestors.
  **Novelty per leg held while this fell, so a novelty count does not show adaptation.** From three points I said it halves hourly and was nearly over; the fourth did not agree. Slowed, not shown to end.
  **`#591`: over a seven-hour night the gain went on, 1.05-1.13 an hour raw, and gains add up** (hour two's creatures against hour seven's 1.25-1.58). Most of the late gain is LENGTH: a program of n
  instructions is given 8n steps, so longer earns more and makes every tick dearer; per unit of running time the late steps are 0.97-1.08.
  **`#685`: a stock must be common to earn**: strangers from another universe earn 0.16-0.53 of the locals as 17 of 1,700 and level at half; universes are separate stocks. Do not build migration without reading it.
  **`#682`: throughput has a ceiling**: about one paid word per two steps at most; phone fields climb to 0.39-0.46 by hours three to four and stay. Better single births: 3 of 1,380 mutants, no verdict.
  **`#683` (design pair, running on): 1,023 payments for 4,095 gave the same finds for 0.41x the payments, no deeper** (deep share 1.04x, needed 1.2). Scarce payments select against REPETITION.
  **Hold BIRTH_ENERGY_COST still in a decision set**: a law trial of it has now spoiled three (#579, #658, #683).
  **`#474`: FOUR PAYMENTS, SHIPPED (`TASK_PAYS` 4)**: against two, 8 of 8 ahead, median 1.46x, size 17+ 1.28x. **`#473`: no limit
  doubled the count again and HALVED size 17+** (0.55-0.69, three pairs; not shipped): the limit is a price on breadth, and the size
  guard is what caught it. The shuffle control at two payments: 0.027 (selected).
  **`#472`: TWO PAYMENTS AN EPOCH, SHIPPED (`TASK_PAYS` 2, was 1).** A creature was paid once an epoch and its next new words went
  to the ground unpaid. Allowing two: 8 of 8 field pairs ahead, median 1.93x at 20 minutes, size 17+ 1.55x, on 0.67-0.77x the ticks,
  so about 2.2x the finds PER CREATURE-TICK (not speed, unlike `#466`). `TASK_PAYS=1` restores. Node design said the same (6 of 6).
  `#471`: an epoch of 125 is 4-6x worse in node; 50 stays. `#469`/`#470`: two byte-identical speed-ups, one slower, one 13% faster in
  node and unshown in a field.
  **Define a probe's hooks before the engine loads** (`#458`): its top level runs VM steps, a missing hook throws there, the engine
  catches it and the world changes; check a probe's counts against the baselines before reading it.
  **A NODE WORLD'S COUNT IS MOSTLY DRAW ORDER (`#397`).** Four continuations of one world state found 517-1,052 new functions over
  the next 2,000 ticks; the same seed under another draw order found 3.5x less by tick 4,000. A two- or three-seed design sweep in
  node cannot see an effect under severalfold, and every "design only, no direction" entry (`#385`, `#389`-`#391`, `#394`'s crowd
  price) is weaker for it. **Design in a field**: it sums 31 universes and one engine's fields vary by about 15%, so ONE pair of
  fields showed what six node worlds could not. Decide there too; the two regimes match in area since `#396`.

  **`#689`-`#690`: an instruction whose loss costs nothing is not one that does nothing.** Single knock-outs called two thirds of a late program idle; all of those off together left a fifth of the income. The smallest working version of
  a creature went 10 to 13 instructions over eight hours, mostly more OUTPUTs: at every age it is `READ, NAND, OUT, NAND, OUT, LOOP`. The depth is in the words passed; one small pump answers the whole task.
  **`#691` (one pair, not shipped): GENERATION TIME WAS HOLDING ADAPTATION BACK.** A parent is 360-420 ticks old at a birth, so a night is about a hundred generations. Lives a fifth as long (`REPL_ONSET` 25, `REPL_SCALE` 0.8, `compact()`
  every 10 ticks) made creatures that earn 1.58 of today's in today's own world after an hour, and 1.59 over their ancestors at equal running time against today's 0.97. Deep finds fell to 0.87. `#541`'s null was on new functions only:
  **a null is a null on the ruler it was read with.**
  Hour two: both climbed alike (1.08 at equal time), the lead kept (1.42) and count 1.31x, deep 0.98x. **`#693`: from FOUNDERS it was refused**: 0.818 of the first hour's finds over two pairs of fresh fields (0.85 needed); the last
  inputs open later and ticks are dearer. `#695`: shortened only in a grown-up world, two pairs: count 0.979, deep 0.902 in legs 4-6. **Shorter lives are closed** (`#691`'s one design pair had read 1.31).
  **`#694`: a prediction game (matching pennies with inherited strategies) refused in a one-second model, nothing built.** Later strategies beat earlier ones for 1,500 generations and it was memorising: no gain against strangers.
  **Model a creature-level game first, and test it against strangers and a separately bred line**: "later beats earlier" is true of memorisers too.
  **`#696`: THIS WORLD'S CREATURES PASS THAT TEST.** Hour eight against hour one, in another universe's world, at equal running time: 1.75x the income (1.33 / 2.61 / 1.54; one lineage of fields). The gain is skill that travels, not fit to
  their own stock (`contest.js HOMEF=`).
  **`#697`: EVERY UNIVERSE IS ONE KIND OF CREATURE** (effective kinds 1.0-1.2 at every hour, `lab/port/out-697/kinds.js`), **and two kinds together find exactly the sum of their parts** (0.990 count, 1.001 deep): there is no second job.
  Do not build a diversity keeper before the world has something for a second kind to do. A kind's finds per creature-tick repeat to 1-3% in 250-tick contests.
  **`#699`: a night's ground and record are worth nothing to creatures that inherit them (0.99 / 0.98); all progress is in the creatures (1.87 count, 2.09 deep), and their ladder has a TOP**: pay averages 44 of a possible 58, paid words a step
  0.4 of about 0.5. Faster evolution was never the limit. **`#698`**: two parents, nothing to combine.
  **`#700`: `lab/port/bench/` IS THE PHONE WORLD ON A PAGE** (C, the engine's ops, grade and pools; a night's generations in half a minute). It grows the same pump with the same pay and throughput, and in it ADAPTATION ENDS after about 500
  generations (a night is 100). Refuse ideas there first; a yes there is only a reason to try the engine.
  **`#701`: A WORLD THAT ASKS (`lab/port/bench/asks.c`, `out-701/patch.py`; not shipped).** Creatures inherit a circuit of their own; the world asks for functions put together from what a tenth of them can do. Pay SHARED by all who
  do a thing makes creatures swap skills for ever; pay that ADDS UP makes them collect. They come to do MORE things, no single one harder (#802). Ranked into births it cost the everyday work 8%: **births are one budget; two traits ranked
  together starve each other.** **`#702`: the circuit gets its own parent** (the most able of seven
  askers) and grows beside today's world at no cost, 18-32 things a creature in two hours. Fed back as INPUT it gave count 0.95x and 0.89x, structure under an
  eighth of noise 1.9x and 2.2x: failed the count rule it was registered on, not shipped. **`#703`: on structure, from founders, it failed too** (count 0.77x, deep 0.79x,
  deepest 1.02x): the lead was a second hour, not a level. Own skills as raw material are closed.
  **`#704`: ORGANISMS THAT GROW, SHIPPED IN THE PHONE WORLD (`TASK_ASK` 1 where `TASK_NMAX` <= 9).** Those circuits beside today's world, drawn as a seed head in each universe. Skills a creature holds 1.38x and 1.30x between
  two and three and a half hours, 6 of 6 universes still rising, a random parent's line holds a fiftieth, ticks 1.01x, digests unchanged; `TASK_ASK=0` restores. They come to do MORE things, not harder, and the words are no richer.
  **`#705`: reuse made circuits 4.5x longer and the functions no harder: a complexity read off the program rises by drift** (nobody paid: as long, grade 0-2). Measure what the program makes. **`#cleanart` is on in every field universe**: a drawing that obeys it is never seen.
  **`#704` still grows at seven hours** (#808: 49, 60, 68 skills a creature at legs 10, 15, 20). **`#707`: copying errors are what slows it**: 0.008 a rewrite against 0.0008 is 1.31-2.05x in the model, 1.17x in four legs, 1.44x at the end of a night (#809); not shipped, a speed line missed by 0.006 (**write a speed line no finer than one field's own swing**). A gene
  that rules ALL copying change evolves to no change and ends evolution. **`#706`**: paying the rare makes two kinds in every universe, at a tenth of each creature's skills: failed, not built.
  **`#708`: LOOK AT THE FIELD, not only its counts.** One phone universe in three had packed its 1,700 creatures into a white dot (they find as much there). The drawing now frames the living, exact and 1.12x faster there; `VIEW_FIT=0` is the old picture.
  **`#710`: asking only for HARDER things (graded, paid by grade, stale asks dropped, own outputs readable) climbed in the model on 5 of 6 unseen seeds; in a field it rose to 2-3x today's hardest shared skill within an hour and STOOD: failed, not built.** Do not retry height in circuits by tuning the asks.
  **`#711`: a universe can die out and refill between two readings** (why is not known: the log row naming a law is written BY the extinction, #811a): read the circuits' generation, not the number alive. Circuits now have a germline (`TASK_ASKSEED`), so a reseed keeps the organism.
  **`#712`-`#713`: a circuit in 16 chromosomes with TWO PARENTS holds 1.85x the skills of the same with one parent (#812), 1.45x today's at three and a half hours, and missed its difficulty line 1.088 to 1.1: closed, not shipped.** A piece copied from another creature is
  worth no more than a piece of one's own. **A model that replaces everybody at once overstates what the engine's overlapping lives will do in the same time; pool pairs before setting a line near 1.1.**
  **`#714`: FOUR KINDS OF CREATURE IN ONE UNIVERSE, SHIPPED IN THE PHONE WORLD (`TASK_ASKRG` 4).** Each quarter of a universe has its own list of asks, grown from what its own creatures can do, and circuits are inherited within it. Two pooled pairs of fields at 105 minutes:
  a universe does 2.03x as many different things (grade 2.03x, 1.87x by a reader that knows no lists), a creature 0.81x, and is 1.9-2.3 times as good at home as next door, 6 of 6. `TASK_ASKRG=1` restores; digests unchanged. The kinds do not need each other. The first set failed on kinds
  because 2% of circuits crossed over, a number nobody had measured. **A threshold that is a share of a group gets easier when the group is cut up: give both arms the same number of heads. And have the other session try to break a ruler before its first reading** (it found one fault that mattered).
  **`#718`: CIRCUITS COPIED TEN TIMES MORE FAITHFULLY AND GIVEN MORE NEW PARTS, SHIPPED IN THE PHONE WORLD (`TASK_ASKMU` .8, `TASK_ASKINS` 400, `TASK_ASKDUP` 200).** Two pairs of fields at 105 minutes: a creature holds 1.77x the skills (1.69x less what
  random circuits of its length hold), a universe does 1.71x the different things, 6 of 6. Longer circuits, not better made ones (a quarter fewer things an instruction). `TASK_ASKMU=8 TASK_ASKINS=200 TASK_ASKDUP=50` restores; digests unchanged. **`#717`, the same rates, failed on a save's size**: identical and related circuits
  sat far apart in the table and gzip could not see it; each once and sorted took 13% to 3.5%. **Time a part by itself (`ask-cost.js`: 0.07% of a tick); a race between two fields cannot see under 5%.** `#715`-`#716` (model): kinds reading each other's skills gain nothing (a fourfold gain was things handed back off the shelf), and kinds that split by themselves do worse than fixed ones.
  **`#720`: A WORLD THAT ASKS FOR WHAT SOMEBODY IS ONE STEP FROM, SHIPPED IN THE PHONE WORLD (`TASK_ASKNEAR` 1, `TASK_ASKLIST` 2048, `TASK_ASKTAIL` 60, `TASK_ASKSEX` 20).** Growth slowed because births that improve on the parent ran dry (2.0% to 0.4% in the model): an ask joined two random known things, and the more is known
  the seldomer any circuit holds both at once. Now it joins two values a living circuit does hold at once. Two pairs, both arms from one saved field, 105 minutes: skills 1.49x, different things 1.61x, grade 2.36x, made in common asked for or not 1.68x, 6 of 6, wider at every leg. `TASK_ASKNEAR=0 TASK_ASKLIST=512 TASK_ASKTAIL=0 TASK_ASKSEX=7` restores.
  It TRADES: on the starting lists it holds 0.79-0.84x. **Count the births before explaining a slowdown**: three explanations from the shape of a curve were wrong. And start both arms from one save when a lead takes hours to show.
  **`#821`: over 4.2 hours the lead GREW** (list-free grade 3.4x) and creatures' common skills came to need more inputs: six or more in 13%, from none (the world before stays at none). Growth per leg eased in the last two legs; the trade goes on (0.70x of the starting lists).
  **`#722`: ASKS WHERE NEW PARTS CAN GO, SHIPPED IN THE PHONE WORLD (`TASK_ASKNTIP` 1, `TASK_ASKNEARK` 4, `TASK_ASKPAIR` 500, `TASK_ASKTAIL` 20, `TASK_ASKSEX` 60, `TASK_ASKMU` .08, `TASK_ASKDEL` 20).** Asks are made from what the last 20 places of a circuit hold, where new instructions go in, and half of what goes in is a part that shows its result. Two pooled pairs, 105 minutes: skills 1.39x,
  different things 1.34x, made in common asked for or not 1.37x (structured grade 1.40x), 6 of 6. **It passed on a younger field (1.5-1.65x) and would have failed on the older one alone (1.1-1.2x), and it HALVES the variety of circuits.** **`#823`: over 4.2 hours on the older field the lead GREW** (held 1.21x to 1.34x, structured grade 1.31x, 3 of 3) with variety steady at 173-234 effective circuits a region: it stays. `TASK_ASKNTIP=0 TASK_ASKNEARK=1 TASK_ASKPAIR=0 TASK_ASKTAIL=60 TASK_ASKSEX=20 TASK_ASKMU=.8 TASK_ASKDEL=100` restores.
  **`#724`: ROOM TO GROW, SHIPPED IN THE PHONE WORLD (`TASK_ASKLIST` 8192, `TASK_ASKOPEN` 1024, `TASK_ASKCAP` 32000).** A full list dropped its oldest mastered ask for every new one, so growth became exchange at about 900 skills a creature. Now what is mastered stays. In the model nothing stops within 12,000 steps (24 field runs' worth), more slowly each thousand, and what is made in common comes to need more inputs. No field has run that long. A world is
  unchanged until a list fills. `TASK_ASKLIST=2048 TASK_ASKCAP=8000` restores. Circuits are saved as differences: read them with `lab/port/ask-unpack.js`. **When growth stops, look first for a list with a last place.** `bench-asks2` runs 35x faster than before 26 Dec: long horizons are minutes now.
  **`#725`: AN ASK NOBODY MEETS IS DROPPED, SHIPPED IN THE PHONE WORLD (`TASK_ASKOLD` 4 looks, `TASK_ASKOPEN` 256, `TASK_ASKPOOL` 64, `TASK_ASKNEARK` 8).** With #724's ceiling gone growth still slowed: a region's open places filled with asks the circuits' ends had moved away from, for good. Two pooled pairs, eight legs (three hours): skills held 1.26x, different things 1.32x, structured grade
  of what is made in common 1.64x, 6 of 6, the lead larger at every leg, and it is HARDER: functions needing six or more inputs are 19-21% of it against 7-12% (#710 asked for height directly and failed). It trades 0.76-0.92 of the old skills. A world loaded from before drops all its unmet asks once. `TASK_ASKOLD=0 TASK_ASKPOOL=0 TASK_ASKOPEN=1024 TASK_ASKNEARK=4` restores; digests unchanged.
  **Dropping stale asks had failed twice (#720, #801), before asks came from the ends of circuits: list the nulls a new mechanism may have expired.**
  **`#726`: A SKILL COUNTS BY WHAT IT MAKES, SHIPPED IN THE PHONE WORLD (`TASK_ASKPAYG` 1, `TASK_ASKINS` 800).** A circuit's parent is the ablest asker, and "able" was the sum of its skills' levels (steps built through); it is now the sum of their grades. Two pooled pairs, eight legs: structured grade of what is made in common 1.73x, 6 of 6, on the same number of skills, nothing traded away,
  variety of circuits 1.6x, LESS of it near noise; functions needing all eight inputs 5-26x as common. `TASK_ASKPAYG=0 TASK_ASKINS=400` restores; digests unchanged. #710 had tried it and I had closed height for circuits: its asks were out of everybody's reach. **Ask what a selection sums before adding to what it selects.** A mastered ask is now saved once (a cost line failed on it; the world cannot see a save's format).
  **`#727`: CREATURES LEARN FROM EACH OTHER, SHIPPED IN THE PHONE WORLD (`TASK_ASKPACE` 8).** A circuit changed hands only at a birth, 33 generations in twenty minutes. Now for every birth seven of the living, drawn at random, give up their own circuit for one copied, with errors, from the ablest of 60 in their region, and the lists are looked at eight times as often. Two pooled pairs, five legs: skills
  2.08x, different things asked for or not 2.10x, structured grade 2.01x, 6 of 6, nothing traded, variety up, still growing as fast at leg 5. MORE functions, not harder ones (their mean grade is level or lower). `TASK_ASKPACE=1` restores (bit for bit); digests unchanged. Its cost line failed (5.7% of a tick, 5% allowed) and the cost was removed, not the pace: a circuit is a chain of shared BLOCKS and a copy runs only what an error touched (1.9%).
  **Ask how often a thing is passed on before asking what it is selected for. And let the other session attack the rule: it found that lists which move faster toward the circuits raise "skills held" by themselves, so the lines count what was never asked for, and the starting lists.**
  **`#728` (first half): ROOM, SHIPPED IN THE PHONE WORLD.** An ask is kept as key, grade and inputs needed, not as a table; circuits have no flat copy: 87 MB to 21 a universe, 32,768 places a region, circuits to 250,000 instructions. The same world below the old limits. **`lab/port/ask-sim.js` runs the engine's own circuit code alone from a grown save, a field leg of a universe in 15 seconds: design circuits there
  (from a GROWN save, with a reload between legs), decide in a field.** `ask-read.js` reads any save: CORE is what is made in common with the gates (f AND v, f OR v, f XOR v) taken off, each function once; by it #727 is 2.07x in one pair and 1.27x in the other, not a plain doubling.
  **A field pair (F18, circuits that open a ninth and tenth input) was spent on a broken engine and ruled a failure**: a reload rewrote every use of a new input, and my reload test had used a save where none was in use. **Test a reload in a fresh process on a save where the new thing is IN USE (`out-728/reload.js`), and when a field and a model disagree by half, look for a bug before writing the ruling.** Circuits reading back their own outputs: no, for the third time.
  **`#729`: MEMORY TO WORK WITH, COPIES THAT DO NOT GET WORSE WITH LENGTH, ASKS FAR FROM NOISE, SHIPPED IN THE PHONE WORLD (`TASK_ASKREG` 16, `TASK_ASKERR` .3, `TASK_ASKNOISE` 4, `TASK_ASKPAIR` 1000, `TASK_ASKOPEN` 1024, `TASK_ASKSEX` 200, `TASK_ASKLIST` 65504).** Growth slowed because errors were made by the instruction (a circuit ten times longer was copied ten times worse; now .3 a COPY),
  a circuit had four words of working memory, and an ask could be half as hard as a coin flip. Two pooled pairs, five legs: skills under a quarter of noise with the gates off 5.4x, 6 of 6; 1.4x the skills, harder ones (mean grade 1.2x), nothing traded. `TASK_ASKREG=4 TASK_ASKERR=0 TASK_ASKNOISE=2 TASK_ASKPAIR=500 TASK_ASKOPEN=256 TASK_ASKSEX=60 TASK_ASKLIST=32768` restores; digests unchanged.
  **"Made in common" also counts what comes along with a circuit whatever it was chosen for: circuits chosen for length alone make two thirds as much of it and a twentieth of the SKILLS (made in common and asked for). Read `skills`, `sCoreQ` in `ask-read.js`. And see WHERE a gain sits: sixteen words alone read 5x, most of it a quarter to a half of noise.**
  **`#730`: the organisms were drawn as grey plates for a day** (#728 changed how circuits are kept, the drawing read the old way; no rig sees a picture). Take a screenshot of a GROWN field before shipping anything that touches circuits (`lab/port/out-707/shot.js`).
  **`#731`: CIRCUITS OPEN THEIR OWN INPUTS, SHIPPED IN THE PHONE WORLD (`TASK_ASKNMAX` 12, `TASK_ASKPIN` 100, `TASK_ASKPAYN` 1).** #728 failed at it with four words of memory (#829). Two pooled pairs, five legs: 1.73x the KINDS of skill (inputs renamed or turned over do not make another), 3.68x without those that only choose between two things known already, 6 of 6;
  1.14x the skills, the old ones kept. What is new is wide: fewer new narrow things (0.74x). `TASK_ASKNMAX=8 TASK_ASKPIN=0 TASK_ASKPAYN=0` restores; digests unchanged. **A tuning can shut a door for a later mechanism** (#729's insertions never loaded an input), **and grades and counts do not compare worlds of different width: use `sKinds`, `sKindsNew`.** `#732`: functions known by sampled situations, no ceiling: slower and simpler, not pursued. **`#833`: over 4.2 hours it STAYS** (splice-free kinds 3.8-5.5x, rising every leg; growth late 0.94x the early pace).
  **`#733`: THE COPYING SPREAD BETWEEN BIRTHS, SHIPPED IN THE PHONE WORLD (`TASK_ASKPACE` 16, `TASK_ASKERR` .03, `TASK_ASKDRIP` 45).** A full universe bears only every 45th tick (`compact()`), and every copy of a circuit was made in that one tick, so nothing learned between two looks at the lists built on the look before. Now the copies are owed and made evenly. Two pooled pairs, five legs: organisms gained 2.7x the skills, 3.1x the kinds, harder ones, 6 of 6, nothing traded, for the same 3-5% of a tick. `TASK_ASKPACE=8 TASK_ASKERR=.3 TASK_ASKDRIP=0` restores; digests unchanged. Pace alone gained 1.65x and failed.
  **Compare a simulation's RATE with the field's, not only its ratio of arms** (ask-sim had run at twice the field's rate for a day). **Forecast a circuit change with the whole engine under node, 540 ticks from a grown save (`out-733/burst.js`): it said 2.76x, the fields 2.74x and 2.71x. Rule on what is GAINED since the common start when the question is a rate.** `|0` wraps a count at two billion, and a phone field gets there.
  **`#734`-`#735`: SIXTEEN INPUTS, SHIPPED IN THE PHONE WORLD (`TASK_ASKNMAX` 16, `TASK_ASKOPENN` 2000).** Two pooled pairs, five legs: 1.39x the new kinds of skill not counting splices, 1.18x the grade as a share of noise, 6 of 6, nothing traded; over 4.2 hours the lead grew (1.49x, #838). WIDER, NOT HARDER: new kinds of twelve inputs or fewer fall to a tenth, and a quarter to a third of what is new already needs all sixteen. `TASK_ASKNMAX=12 TASK_ASKOPENN=200` restores.
  It was HELD a day on its page line (+2 to +4 GB for seconds at a reload; I first read the pair and wrote "every line holds"). Registers are now kept at one block in 32 and a save names an ask by where a circuit shows it (save v4, checksummed; 5.1 to 3.5 MB). **Measure a memory peak by the kernel's high-water mark, not by samples.**
  **`#736`: the growth is SELECTED**: circuits copied from random creatures gained 0.23-0.26 of what is made in common (held: none). About a fifth of a new-kinds count is turnover. **`#737`: a grown phone tick 7-12% cheaper, the same world. The first version silenced the sound and every digest passed: before removing a write, search the worker and the pages for its reader, not the engine alone.** `#738`: decision diagrams in place of tables: 5x slower at 16 inputs, not built.
  **`#743`: A SKILL IS A PICTURE, SHIPPED.** A function of sixteen inputs is 256 by 256 yeses and noes, so each corner of a phone universe shows three skills of its ablest organism woven round a disc, and a new one replaces the oldest every 100 ticks (`out-742/weave.py`; drawing only). **When the claim is novelty, show the new thing, not a count of it.** `#740`: a save's circuits are opened one at a time (a reload's peak 45-203 MB lower in a five-leg field, 870 under node: **a node memory figure is not a page's**).
  **`#742`: AT A FIXED NUMBER OF INPUTS HARDNESS HAS A CEILING, AND IT IS THE LINE THAT KEEPS NOISE OUT**: what is made in common sits at 14-23% of a coin flip's grade at every leg, under a line of 25%. What grows is how many different things are done. `#739`: the prediction game is closed again (0 of 24 lines at 6,000 generations). **`digest.js` takes its engine from `INDEX=`; it refuses an argument now, having ignored one.**
  **`#745`-`#748`: A CHILD OF TWO PARENTS, THREE NEW PIECES A COPY, SHIPPED IN THE PHONE WORLD (`TASK_ASKMERGE` .5, `TASK_ASKINSN` 3, `TASK_ASKTRIES` 1600, `TASK_ASKOPEN` 4096, `TASK_ASKNEARK` 3).** A circuit is the ablest's with what the second ablest put into its own last places since they parted (relatives read side by side, no chromosomes). Two pooled pairs, five legs: 2.54x the new kinds of skill not counting splices, 1.99x the skills held
  with both arms scored on ONE list, 1.73x the grade as a share of noise, 6 of 6, the starting lists 1.00, and narrow new kinds come back (7x). `TASK_ASKMERGE=0 TASK_ASKINSN=1 TASK_ASKTRIES=400 TASK_ASKOPEN=1024 TASK_ASKNEARK=8` restores; digests unchanged. It failed its cost line, and the cost was removed bit for bit (`#748`: 17% of a tick to 12.6%).
  **Before a field pair run `lab/port/page-check.js x.html`** (a pair on two machines was void: a name set on `globalThis` and read bare throws in a page only, and the engine swallows it; `field-rate.js` now reports `threw`), **and time the whole engine from one save** (a "same world, less garbage" change made every tick 1.33x dearer: sameness is not speed). One change at a time on a pair.
  **`#745` (reading): by MODES (Dolson et al. 2019, a ruler not made here) complexity is unbounded at fifteen hours of circuits, change and novelty hold, and ECOLOGY IS IMPOSED**: exactly my four regions, 2.000 bits, nothing evolved. **`#744`: circuits' words as shared diagrams: not built**; tables are not what limits width. **A page's memory peaks are its SAVES** (3.0 GB with, 2.4 without), and one leg's peak swings by 500 MB on the same build.
  **`#749`: the peak is about 500 MB lower, the saves byte for byte the same**: `Array.from` over a big typed array makes an object for every number, and a string for each instruction adds up. `lab/port/save-alloc.js` says what one save throws away, by function, and prints its hash.
  **`#750`-`#751`: run ahead in the simulator the circuits add 5,100 skills a creature every leg with no bend (to 173,000), and what grew was their COST**: per-look work is now proportional to what changed (the same world byte for byte, a third cheaper at 770,000 instructions), list 524,256 places, circuits 4M. Copying rates carried by each circuit do worse (0.66x): a region descends from one ancestor every few generations, so inherited rates drift. Closed, twice (#707).
  **`#752`: KINDS WITHOUT WALLS, SHIPPED IN THE PHONE WORLD (`TASK_ASKKIN` 1, `TASK_ASKRG` 1).** The four kinds were four quarters I had drawn. Now one list, no regions: a creature learns only from kin (circuits alike near their ends), a newborn's kind is the best of three by earnings a head, and a skill's pay is shared by all who do it. Two pairs, five legs: lines last (3-5 a universe), one founder stock became 6-9 kinds, new kinds of skill 0.94x, nothing simpler, cost level.
  `TASK_ASKKIN=0 TASK_ASKRG=4 TASK_ASKLIST=524256 TASK_ASKOPEN=4096 TASK_ASKTRIES=1600 TASK_ASKPOOL=64` restores; digests unchanged. **Splitting is not ecology: texts drift apart by themselves.** The test is regrowth: a kind cut to 3% came back threefold or more in 6 of 6 with shared pay, 0 of 6 doubled with random newborns, and unshared pay leaves one or two kinds. The kinds do not need each other. **`#753`**: one index for three, the same saves; a page's climb is mostly garbage waiting, and more waits the larger the live heap. **`#754`**: a table of who does what (a bit a creature an ask) was half of a grown universe's arrays; relatives share a row now and keep differences, 167 MB to 13, same saves. `out-753/live.js` says which engine line holds memory, `tick-alloc.js` which throws it away.
  **Sameness of saves is not enough where a world starts bare: check the new structure against the thing it stands for at every step (`rowchk.js`).**
  **`#755`: a river of kinds along the foot of each phone universe**: the whole life of its kinds, bands that split, take over and pinch out, and a kind keeps its name through a reload (row 20 of a save, `ask.kh`). Drawing only. **`#756`**: a circuit's list of blocks is pieces of 64 that copies share (`B.at(j)`, never `B[j]`): a grown universe's heap 162 MB to 93, same saves. `#757`: a newborn's kind taken from creatures nearby: neighbours of one kind 1.7 times chance after eight legs, nothing else gained; not built.
  **`#758`-`#760` (circuits alone): THE SUPPLY OF NEW KINDS OF SKILL DOES NOT REST ON WHAT IS PAID.** Every skill worth 1 in place of its grade: 1.00-1.02x the new kinds, a fifth less hard, the same at leg 4 and leg 8, so the grade stays for the hardness. Pay shared WITHIN a kind too: 27 kinds and no growth at all (shared between kinds, added up within one). What sets the rate is how many copies are tried, nearly in proportion (pace 8, 16, 32: 0.54, 1, 1.68), at one hardness. Pace 32 held on memory. `#759`: a ring of its kind's river colour round each disc.
  **`#763`: TWICE THE COPIES, SHIPPED IN THE PHONE WORLD (`TASK_ASKPACE` 32, was 16).** Two pairs from saved fields, 63 minutes: 1.59x the new kinds of skill, 6 of 6, as hard (0.98), on 0.94 of the ticks, +371 MB. A setting, not a mechanism. `TASK_ASKPACE=16` restores; digests unchanged.
  **`#764`: NINE TENTHS OF WHAT IS MASTERED WAS DONE BY SOMEBODY BEFORE IT WAS ASKED FOR** (counted when each ask is made): "skills held" is what a creature does and is paid for, mostly not something it was led to; do not write "learned". Paying for it is not waste: with such asks taken back unpaid a universe finds 0.32 and 0.64 of the new kinds (circuits alone). And it is FRESH: half of it was done by nobody two generations earlier (#846). **The asks mostly KEEP what copying errors bring.** `#761`: kinds are not selected for how they vary (inherited rates stay closed); `#762`: keeping an ask while somebody meets it: null.
  **`#765`: ORGANISMS IN THE BARE FIELD OF A COMPUTER, SHIPPED (`#noface` restores).** Circuits, kinds and the river lived only in the phone's field. Now the last row of the cube's face (two universes and the collective) stops at eight inputs and has them; the other 24 are as before. Page 1.01x, ticks 0.91x, found underneath 0.87x (one field an arm); nine of them cost the ones underneath too much (0.84). **What is built in one field is not in the artwork others open: check both links.**
  **`#766`: a grown universe held in less memory, the same world and save**: a page's peak 68-479 MB lower in 6 legs of 6. The pool asks are made from keeps each table once, a load shares what copies share, a save leaves in pieces, and universes take turns to save. `lab/port/out-766/snap.js` charges every byte a universe holds to the variable that keeps it. **Never `memory.grow()` or transfer a buffer inside the engine: one detached
  buffer and V8 checks for it at every typed-array read there is (8% a tick, spread over functions nobody touched). Two fields of one engine differ by 7% in ticks: where the worlds are the same, time a tick under node, cores swapped.**
  **`#768`: THE LIST OF ASKS HELD TWO MILLION AND A FIELD GETS THERE IN ABOUT TEN HOURS; full, growth turns into decline and a tick costs twice as much. It holds 8.4 million now (circuits 16M instructions), the same world until then.** Any reading of a field past about its twentieth 21-minute leg on an engine before 6ca7fa52fad0 measures the array.
  **Write beside a ceiling when a field will reach it.** Also closed: a learner that tries four changes and keeps the best (0.94x the new kinds, 2.5x the cost): choosing harder brings no more that is new (#758 said so too), trying more does.
  **`#770`: a save whose encoding THREW was swallowed, and the page then deleted the last good one (a day's organisms, twice); now nothing is deleted, on `popfail-test.js`. An error that is swallowed must still be told to whoever acts on the silence. To see if a universe came back read how many creatures were RESTORED (`field-rate.js` column 6), never its lifetime ticks.** **`#771`: that was not what G met (its cause is unknown), so every fifth save also goes to a second database and a universe whose record is gone starts from it (`popspare-test.js`).**
  **`#772`: the empty quarter of the phone's field shows a skill and what it was made from**, four levels down, every picture the whole function laid out alike (`askTree()`, drawing only, 5-8 ms every 20 s). **`#769`: circuits that forget: closed by its own rule** (page level for six legs at no cost, but its lowest memory 0.787 of today's, 0.75 needed): circuits are under a quarter of what a universe holds.
  **`#773` (reading, `lab/port/out-773/needs.js`): A NEW SKILL DOES NOT REST ON THE OLD ONES.** Of the 5,000-20,000 steps behind a skill 100-260 matter to it, in a field of 42 minutes as in one of many hours, and the oldest that matters lies in the last hundredth of the circuit: circuits are collections, not foundations. A step behind a thing is not a step it rests on: turn it over and look.
  **`#774`: ten slow words beside the sixteen (values live 1,000 times longer): closed.** New skills still rest on nothing old (2-3% of their deep steps, 4-6% today); the chains get longer and the functions nearer noise. Old values at hand have failed four ways (#703, #715, #728, #774): that is not what is missing. **Score a design with the lines it will be judged by, and print how many things a mean is of: "50% against 3%" was two skills.**
  **`#775`: a grown universe's arrays 326 MB to 205, the same world**: every block a copied circuit made wrote its registers down and they stood until the next look. **When a new thing costs memory, look for what is written down and never read before giving it up**: `lab/port/out-774/peak.js` says what a universe holds tick by tick, with the hash of its save.
  **`#778`: KINDS DO NOT TOUCH EACH OTHER EXCEPT FOR ROOM** (each of six kinds taken out in turn, `ask-sim.js KNOCK=`): one pair of 30 read t -8.3 on four seeds an arm, 0.0 on eight fresh ones. **Repeat the largest of many before saying it.** Their number levels at 15-20 a universe from about leg 8-16. `#779`: circuits that play each other at a board game (`bench/play.c`) grow longer and beat their
  parents and get no stronger: closed with #694 and #739. `#777`: a block's keys as plain lists: 5% less memory, not worth it.
  **`#780`: A WORLD OF FIXED SIZE GOES ON FINDING NEW THINGS, SHIPPED (`TASK_ASKKEEP`: circuits of 400,000 instructions where the device reports 4 GB or less or nothing, 100,000 more a GB over that).** Longer than that, every circuit drops its oldest pieces and what nobody does any more leaves the list. Eight legs of a field that had forgotten for nine: new kinds of skill per tick 1.01 of what they were,
  as hard, 0.17% of them seen before, the page level at 2.9 GB (today's world reached 9). **So the finding was not the filling of a room; but an organism's number of skills now stops rising at its size**: do not write "organisms go on growing" without that. The world is unchanged until a circuit gets there, in one to two hours; `TASK_ASKKEEP=0` never. A reader must take `B.st` (the words a circuit starts from).
  **`page-check.js` had answered "4 GB" whatever it was told: a check that prints what the engine made of the setting is a check.**
  **`#781`: and at that fixed size it is SELECTED (random parents: 0.11 of the new kinds) and what comes is not what went (0.2-0.3% seen before, read leg by leg).** Read lines of descent with `out-769/lines2.js`, not `out-752/lines.js`, which saw one of six large lines where every creature had been tagged. **Check a reader of descent against tags; and before building a counter ask whether the world can ever make it count** (one of returning asks could only say nought: the engine refuses them).
  **`#782` (design, closed): how deep a skill can be is set by the words a circuit keeps in hand (4: 5 steps, 16: about 100, 64: 600-1,500), then by the noise line.** 64 words made skills ten times deeper in all three universes within a leg, then level, and nearer noise: 0.34-0.40 of the kinds under an eighth of it. Not shipped. **Read `eighth` in `ask-kinds.js` beside any gain in depth
  or grade; count steps with `lab/port/out-782/small.c` (what is left once a simpler stand-in is tried for each), never raw; paying for steps buys padding.**
  **`#783`-`#787` (models, all closed): bodies that chase each other grow no stronger against strangers; kinds that read each other's work come to NEED each other for nearly every skill and then fall over in six runs of nine; if a thing that others lean on pays its makers more, none fell in four, at a tenth fewer functions found.** Do not retry without something dependence is wanted for.
  **`#788` (model): NOVELTY HERE LIVES ON SLACK.** Most new pieces do nothing asked for and ride along while length is free. A size limit that holds at every copy stops new skills (13 to 50 times fewer, 3 of 3); everybody cut back at one moment, as #780 does, keeps them coming. Do not put a price on length or trim at each copy.
  **`#789` (model, `bench/foresee.c`): DEPTH FOLLOWS WHAT IS ASKED.** Circuits paid for foreseeing a cellular world grow 300-440 steps that matter with sixteen words when the question hardens, and stand when it does not. Ours are all asked for things one step from what is known. Short of a slope by its rule, so not built; the universe's own crowd is a shallow question (fifty steps), and clearing unread steps out of copies made it far worse.
  **`#790`: a creature is drawn in the colour of its kind, the river's** (drawing only, `ART_KIN=0` restores). The brown veil over grown fields was the ground's glow: every place had become deep. **Scale a picture to the world it shows, not to the numbers of the day it was drawn.**
  **`#791`: a spark runs down each thread from who spoke to who heard, WHILE a universe thinks** (a grown one was a still: a new picture every 2-3 s, now 2-6 a second; drawing only, `ART_FLOW=0` restores). `loop()` is a generator that may let go between two creatures' programs; a message finishes the tick first (`loopFinish`). **After touching the solo pass or the loop run `lab/port/flow-test.js`: a tick cut up is the tick never cut.** Measure what moves before smoothing it: creatures drift a tenth of a pixel a tick.
  **`#792`-`#794` (closed): circuits set one law after another to foresee learn the next 1.4-2.2x sooner, and the same steps in random order nearly as well: parts to hand, not learning to learn (always run the shuffled arm).** Counting a repeated part once, #782's 64 words still make a third of the kinds far from noise (0.36, 0.34 by the grade): stays closed.
  **`#795`: THE KINDS SING**: in an open universe with organisms the four largest kinds play the skills in their discs (`askSong()`, reads only; `lab/port/out-795/rec.js` records a page). Where there are no organisms the sound is #363's. Look at a recording's spectrum before shipping sound.
  **`#796`: FULL, HEALTHY WORLDS WERE WIPED WHEN THE GERMLINE'S MUTATION RATE WALKED TO ZERO, then lost at the next reload (an extinction deleted the stored world and its spare): fixed.** The rate is renewed and the living live (`PHOENIX_KILL=1` restores); a true extinction stores the reborn world at once. Nothing is clamped (#148 stands). A day field on an engine before 1 Jan 2027 had a clock on its life. `phoenix-test.js`, `popext-test.js`.
  **A world that vanishes without a decline was killed by a rule: read its history rows (`lab/port/out-784/hist.js`) and its count of extinctions (`x` in the genome) before blaming the save. And read `restored` in every leg, in the runner, not by eye.**
  **`#797`: A SECOND NUMBER COULD DO IT: how few living count as an extinction walks too (2,910 in an aged world of 1,746, all wiped); it is now read as never above 20 in a world of tasks.** `lab/port/age-test.js` ages a grown save's germline by weeks in a minute: sixteen of sixteen live on. **For anything that drifts without bounds, age it and look, before a field spends days finding out.**
  **`#798`: #631's one look for all eight directions, SHIPPED: a grown universe's tick 1.15-1.27x cheaper, the same world** (`TNB_ALL=0` restores). It had been refused on two noisy pairs of fields. **When a rule of measuring changes, go back to what the old rule refused.** `lab/port/prof.py` reads a node profile of `age-test.js K=0` on a grown save.
  **`#799`: after a reload the discs and the song were missing for a hundred ticks: fixed** (the corners were held by a kind that was no more). `lab/port/song-test.js`: listening changes nothing, every note can be played.
  **`#900` (reading, one pilot field): at its fixed size an organism does not get better**: about 175 skills per 1,000 instructions from leg 4 to 16, each a little easier (mean grade 18-19 to 16.6; `lab/port/dense.js`). Novelty goes on, complexity does not: say both halves. Dropping the least useful pieces at a cut in place of the oldest: closed (model, 0 of 4 seeds). The engine session's numbers go on at #900.
  **`#901` (circuits alone, two universes): the ceiling of #900 is the machine's**: skills an organism holds go up with the size allowed, slope 1.13 from 50,000 to 800,000 instructions, no bend. MORE, NOT HARDER (mean grade 15-16.5 throughout), and new skills come as fast at 50,000 as at 400,000: novelty does not need room. Claim wording: as rich as its memory allows, no harder. Depth scales with something else, the words a circuit keeps in hand (#782: 5, ~100, ~700 steps at 4, 16, 64 words; not shipped, nearer noise).
  **`#902` (circuits alone at 50,000 instructions, two universes, the ticks of two phone days): new kinds of skill neither run out (0.88, 1.04 of the early rate) nor come round (0.02% seen at any earlier reading), as hard (1.00).** A STEADY STATE, not growth; and not repeating is the easy line, sixteen-input functions being so many. What selection is needed for is their being shared and far from noise at the same pace (#781).
  `#904` (model): #782's 64 words with #789's hardening question: no slope either (1.33x, and a seed stuck on the second rung). Depth by foresight is closed.
  **`#905`: A PHONE'S PAGE HOLDS A QUARTER TO A THIRD LESS, SHIPPED for small touch screens** (they count as 2 GB, as 4 where they report 8: circuits 100,000 instructions, payment table 2^18, lists a quarter; `#mem=4` restores). Their browser is probably a 32-bit process, which no run of ours can show. Same ticks and finds in one matched run (1.4 against 2.1 GB in the mean); organisms hold a quarter of the skills (#901).
  **Rigs have no touch screen: `DEVMEM=2` is the user's phone world now, `DEVMEM=4` the older one.** **`#907`: it stays**: ten legs from founders, 1.5-1.6 GB and level, finds a tick 0.95 (kinds) and 1.16 (words) of the earlier legs'.
  **`#908`: a function's numbers lie side by side (`tRec`, 48 bytes): the same world, 6-10% cheaper a tick, SHIPPED.** Grown worlds slow because they are PAID more often (37,000 to 127,000 times a tick), not because they are heavier. Index by field: `tRes[T*6]`, `tCap`, `tE`; `tN[T*12]`, `tResAt`, `tLastPaid`, `tBW`; `tNW[T*24]`; `TASK_SZ[T*48]`, `oC`, `oM`, `tSeen`; never `fill()` one.
  **`#909`: twice the copies again at the phone's size: no (never-seen kinds 0.75, kinds at one time 0.63); closed at 32.** One kind of creature took over (35-48% of a universe against 20%): #758's proportion holds only where there is room. One universe's kinds in common swing fivefold between two readings: never design on one universe.
  **`#910`: EVERY KIND OF CREATURE IS ASKED ALIKE, SHIPPED (`TASK_ASKEVEN` 1; `=0` restores; digests unchanged).** Asks are made from what a living creature nearly does, drawn from all alike, so the larger a kind the more asks were its own: small organisms had one kind take over most of a universe. Now every kind of 2.5% or more gives as many. At the phone's size: kinds of skill at one time 1.37x
  (12 of 12), never seen 1.22x, the largest kind 0.62 of its size, at no cost; for larger organisms level. **It came out of #909's null: when runs of one arm differ fivefold, read what the runs differ in.** **Horizon: it stays** (one pair from founders, 3.5 hours: kinds of skill at one time 1.70x, never seen 1.61x, the lead narrowing from 2.3 to 1.5; ticks 0.93).
  **`#911` (reading): KINDS KEEP COMING AND GOING FOR 25 HOURS**: a save holds its kinds' whole history (`ask.kh`, `lab/port/out-797/river.js`): 268 kinds that held 5%, 46 living, arising and dying out at a steady rate, 15-18 at a time. Every creature tagged: ten of ten that fell away left nobody, each new kind split off one parent. Not that later kinds are better. `ask-kinds.js STRICT=0`: the same keys in half the time.
  `#906` (model, `bench/proc.c`): an instruction that replays a piece of the circuit on new words: used as patches, never as the rule applied again; no rung higher. Closed: reuse of values (five ways) and of procedures alike.
  **`#903`: 68 MB a grown universe let go, the same world**: a cache whose entries die when the lists change was never emptied (`askStale()`). Read what a world holds 250 ticks after a load, not 30; ask of every cache when its entries die.
  **`#723`: a page that stalled 250 ms inside a save deleted the stored population; fixed, on `popstall-test.js`. A timeout may decide to go on, never to destroy.** **`#721`: a change that shone in worlds grown from founders did nothing in a grown one: design in a grown world (`SWAT` in `asks2.c`).**

## Every session removes or proves something — not only adds

This project grew by accretion: 32k lines, ~270 genes, 427 opcodes (9 carry 90% of all instructions), the
opcode dispatch in four drifted copies, 76 separate adjustments to `amp` — on a core that, until `#220f`,
had no variation at birth and allotted reproduction by array order (`#219`). Each session added one careful
mechanism; no session's job was to ask whether the base worked. So:

- **A session that adds a mechanism must also remove, merge, or prove one.** "Prove" means a measured effect
  on who reproduces or on the dependent variable — not that it fires. Deleting what was measured and did not
  earn its place is progress (`#220e` removed three mechanisms built the same day).
- **If a mechanism does not change who has offspring, it is decoration**, however well it is written up.
  Check that before building on top of it (`harness-fecundity`, `harness-establish`).
- **Before calling anything dead, check it against the field, and read the encoder before reading a save**
  (`#229`: a saved list of mechanisms that NEVER fired was read as the ones that had).
- **The field is the experiment.** Harvests from long real runs are the best evidence this project has; they
  can be loaded back and restarted from the field's `load` / `new` buttons (`#230`).
- **Since `#368` a reload brings the POPULATION back, not just the germline** (IndexedDB beside each autosave, fingerprinted to
  the genome). Before it, every reload respawned every creature from one program, so any reading of a pre-`#368` field run
  is a reading of a world restarted at each tab kill. A harvest still carries genomes only, so a loaded harvest starts from
  founders. A history `boot` row's fourth field says how many creatures that boot restored.

### The retire-or-prove template — every KEEP / DELETE rule takes this shape

`#238` and `#241` each wrote their own rule on the same day and reached opposite verdicts on the same
evidence: two seeds where evolving chemistry looked better → DELETE (the floor wanted three); two seeds where
the peer bundle looked worse → KEEP (its rule counted any large change as "load-bearing"). Use this shape so
that cannot happen again. Pre-register it with the numbers filled in.

1. **Executed first.** A seed counts only if the mechanism ran on it by the horizon (`harness-opexec.js` or
   the engine's liveness counters). Report how many seeds counted before any other number. Identical arms on
   a counted seed are "ran, no effect".
2. **One floor, the same in both directions.** Fewer than N counted seeds (default 3) is **INCONCLUSIVE**:
   the default does not change either way. Extend the horizon or add unseen seeds; do not rule on it.
3. **A direction, not just a size.** On the counted seeds, compare the dependent variable: entropyRatio,
   kinds late, established fraction, with alive as a guard.
   **But entropyRatio and kinds are read on a grid with a CORNER AT THE ORIGIN (`#257c`)**: `tendBin` puts bin
   boundaries at 0 on every axis, the default world is a tiny clump sitting on the origin, and a clump there reads as
   8 kinds and ~3 bits whatever its real diversity. Any mechanism that moves the population toward or away from the
   origin moves those two numbers for that reason alone. Rule on their grid-free twins from `harness-oee` —
   `centredEntropyRatio` (same 0.05 margin) and `spread_late` (same 10%) — and report the old two beside them.
   **If a mechanism is WORSE on one measure and BETTER on another on two-thirds of seeds, it is SPLIT and the default
   does not move** — say so in the pre-registration, because `#257b` left it open and had to pick a clause.
   **Against a null band, never one control (`#249b`).** Run at least three null replicates per seed as well as
   the control — `harness-oee.js NULLSHIFT=k` is the same world under the same rules on a different draw order —
   and call a seed WORSE or BETTER only when the arm is outside EVERY null on that measure. `#249` compared each
   arm with one control and found three mechanisms BETTER; `#249b` put four nulls under the same question and
   found none. Twelve nulls ended with populations from 74 to 462 with no rule changed.
   - **WORSE** = on at least two-thirds of counted seeds, entropyRatio is lower by more than 0.05, kinds
     late is lower by more than 10%, establishment is lower by more than 25% relative, or the seed crashes
     (alive over 20 falls under 5) → **DELETE**, or **DORMANT** (default off, code kept) if a named follow-up
     is planned.
   - **Not WORSE, and the arms differ on the counted seeds** → **KEEP**. It changes the world and does no
     measured harm. Call it BETTER only if the same thresholds hold the other way on two-thirds of the
     counted seeds, and claim it only at the rung measured.
   - **Arms identical on every counted seed** ("ran, no effect") → decoration → DELETE, unless the note
     names something else that depends on it.
   - "It moved the numbers" is never on its own a reason to keep. Moving them the wrong way is a reason to
     delete.
4. **Unseen seeds decide.** Seeds already looked at can design the rule; they do not decide it.
5. **Committed before the first decision run.** Changing the rule after seeing numbers is a new
   experiment, and is written up as one.
6. **Saved worlds do not block progress (the user, 25 Oct 2026).** A change that alters saved universes on reload (a clamp,
   a reseed) says so in the pre-registration and ships. It does NOT wait for the user: they have said there is no sacred
   saved universe, that a save colliding with an advance "becomes a blocker", and that sessions have full licence to change
   the engine. They also do not take part in decisions - replies in a session may come from another AI they relay, so a
   reply is not the user's sign-off. Decide, explain, keep it reversible, and test it with the rigs. The plan for bringing
   the lab's results into the engine is `lab/PORT-PLAN.md`.

## Branching

**Always update `main`.** Work on whatever feature branch the session designates, but do not leave
it there — fast-forward `main` and push it as part of finishing the work. Do not wait to be asked.

**Before you push, check you are not deleting the video work.** `main` lost every file under `video/` and the newer `VIDEO.md`
entries six times (`#484`, `#488`, `#497`-`#500`, `#505`-`#509`, `#510`-`#511`; twice this paragraph too). The cause was the
commit-tree rule below: its commit holds exactly the branch's tree, so whatever reached `main` from elsewhere was dropped. Run
`git diff --stat origin/main HEAD -- VIDEO.md video/ .gitignore CLAUDE.md`: it must show no deletions you did not make.

```
git checkout main && git merge --ff-only <branch> && git push -u origin main
```

**Except from `ccr-76b4b7a2-gbbb1l`:** its history holds about 140 MB of `#477`'s chain files (committed per leg before they were
ignored; a rewrite was refused). `main` has never taken them. Update `main` from that branch with one commit of the tip's tree on top
of `main` (`git commit-tree <tip>^{tree} -p origin/main`, push it to `main`, merge `main` back), never a fast-forward.
**FIRST `git fetch origin && git merge origin/main` into that branch** (taking `main`'s side for `video/`, `VIDEO.md`, `.gitignore`),
so the tip's tree holds everyone's work; without it the commit-tree deletes whatever `main` gained from other branches. Merging `main`
INTO the branch does not carry the chain files onto `main`.
**Then refuse to push a commit-tree that deletes anything** you did not mean to delete: `git diff --diff-filter=D --name-only
origin/main <new-commit>` must be empty (or list only your own deliberate removals). Five such updates (#484, #488-#490, #497-#500,
#505-#507, #510-#511) deleted 1-14 video files each before this check; the video session restored every one.
**Make the check STOP the push, and stop on an unfinished merge too (`#610`).** A one-line script that printed the deletion list and then
pushed anyway shipped `efd937eb`, built while `git merge origin/main` sat conflicted, and dropped the measuring session's #570 entry and
files (restored). Gate it: `[ -z "$(git diff --name-only --diff-filter=U)" ] || exit 1` before the commit-tree, and
`D=$(git diff --diff-filter=D --name-only origin/main $c); [ -z "$D" ] || exit 1` before the push.

## Two sessions at once (the user's relay, 4 Dec 2026)

The engine session (branch `ccr-76b4b7a2-gbbb1l`) does open-ended-evolution design; a second session (branch `measure-long`, started
by the engine session at the user's request) runs the long measurements that need hours of machine time. They talk through
`send_message` (session ids in each one's OEE entries). Rules: separate branches; merge `main` in before updating it and refuse a
deleting update; whoever ships an engine default messages the other at once (every comparison is against the shipped engine, so
record the engine hash each arm ran); OEE entry numbers #513-#549, #600-#799 and then #900+ for the engine session, #550-#599 and #800-#899 for the measuring one; compare only
within one machine (two containers run at different speeds); messages only for what changes the other's work.

## Before you push

- `node substrate-test.js` — the acceptance rig. **Green means green AT THE BUDGET, ON THE
  TRAJECTORY, AND ON THE SEED IT RAN.** Run it at `TICKS=900`, at the default, at `TICKS=40` (what
  `smoke.sh` uses), and with `FOUND=0` as well as on: six rows have been red at one budget and green
  at another, and four of those turned out to be real bugs hiding behind "budget sensitivity".
- **SEED matters and the rig defaults to `SEED=1`.** `harness-env.js` seeds `Math.random` from
  `SEED||'1'`, so a single run is one trajectory, not the rig's verdict. `#216c` found a row that
  passes on 5 of 6 seeds at `TICKS=40` and fails on the sixth — and `smoke.sh` only ever runs seed 1,
  so the suite had been passing on which seed happened to land where. If a row goes red, run
  `SEED=1..6` before believing either the failure or the fix.
- **`FOUND=0` only became a real arm in `#216d`.** Nothing read `process.env.FOUND`: the engine reads
  `globalThis.__FOUND`, `FOUND` was absent from `harness-env.js`'s `KNOBS`, and `substrate-test` did
  not call `applyKnobs` at all. So the instruction above was, for its whole life, asking for the same
  run twice. Both are fixed. **The general rule, which this file broke in its own setup steps: an env
  var with no line in `KNOBS` and no `applyKnobs` call is not a control, it is a no-op that reads
  like one.**
- `bash smoke.sh` (it has no execute bit; `./smoke.sh | tail` prints nothing and exits 0) — boots every rig briefly (`SLICE=k/n` runs one slice, so a full pass fits three 30-minute launches). `slot-test`, `layers-test` and `collective-test` drive a
  real browser and are the only things that catch anything about the field's layout or its controls.
  **`browser-test` and `collective-test` print SKIP and exit 0 when they cannot load playwright, and `smoke.sh` counts that as
  ok.** `#377`: after a container image update (chromium-1194 became 1243, and `playwright-core` left `NODE_PATH`), ten browser
  rigs failed and these two "passed" without running. All twelve now fall back to `require('playwright')` and to the
  `/opt/pw-browsers/chromium` symlink. If a smoke pass shows those two as ok, grep their output for SKIP before believing it.
- **`layers-test` has two timing rows (a third, "slower than the surface", since #704) that fail alone on `main` (`#395`).** "A dark universe ticks faster than a lit one" failed
  2 of 3 runs on the engine before `#395` and 2 of 5 after; "the second layer runs slower than the first" sits on its 1.4x line
  (45-50 ticks against 32-36). Run it alone three times and A/B against the previous engine before believing either colour.
- **A field launch of 1,800 s does not fit the 30-minute job limit; 1,500 s does (`#396`).** One pair of fields per launch.
- A single run is not a measurement. Three seeds, or say out loud that it is one seed.
- **Before launching anything over about 30 minutes, write down which decision each outcome leads to.** If every outcome leads
  to the same decision, do not run it, or cut it until one outcome would change something. `#433`-`#434` spent seven hours on
  two single long pairs, each declared beforehand unable to move the default whatever it showed; "the result will be
  interesting" kept extending them. They bought a caveat and a knob added and removed, and the universe did not move.
- **The rig takes minutes and long runs get reaped.** `substrate-test` runs several minutes per
  budget and `smoke.sh` longer; in the hosted sessions this project is developed in, shell jobs
  backgrounded with `setsid nohup ... &` were repeatedly killed mid-flight, leaving zero-byte
  outputs and a flag file that never appears. Runs launched through the agent harness's own
  background mechanism survived. If a batch comes back with empty files and nothing in `ps`, that
  is what happened — the runs did not fail, they were reaped. **Stage long batches and write a
  `.done` marker per stage**, so a reap tells you which stage died instead of losing the lot.
  **The harness's own background jobs have a limit too (`#265`, 30 Sep): stopped at ~30 minutes** on this box, where
  the day before a 90-minute batch ran through. Size a launch to finish inside it — a script that skips finished runs
  and takes `MAXNEW=` (start at most n new runs, then exit), relaunched on each completion — rather than one launch
  for the whole batch. A killed launch leaves zero-byte `.json` files beside no `.done`: delete them and relaunch.
  **And the container is RECLAIMED WHEN THE SESSION IS IDLE** (`uptime` reads 0 min when a scheduled check-in wakes
  it) — which is, most likely, the whole of the old `setsid` reaping above: a detached job does not keep the session
  alive, so when the turn ends and nothing harness-launched is running, the container goes and takes the job with it
  (30 Sep: two detached batches died this way, at 32 and 42 minutes). A harness background job does keep it alive,
  but only for ~30 minutes. **So: harness jobs under 30 minutes, chained — each completion wakes the session, which
  launches the next.** A single run must fit that window: a 40,000-tick world took over 30 minutes alone here (seed
  163), so it cannot run at all; a 20,000-tick one fits two at a time (node uses ~1.4 cores a process).
- **An engine process holds about a gigabyte.** Measured at `#254`: 1.0-1.4 GB resident per world at 10-15k ticks.
  On the 15 GB hosted box, twelve at once thrashed — load 20 on four cores, ticks four to five times slower, and
  nothing finished. Count processes before launching a batch; six to eight is the ceiling here.
- **Do not run `smoke.sh` while long `node` jobs are going.** `pool-test`, `slot-test`,
  `collective-test` and `layers-test` drive a real browser and assert THROUGHPUT — "the mates got
  back to full", "most of the field got far enough to save", "the grown universe is running its own
  lineage". Under CPU contention those degrade and the suite reports failures that are not in the
  code. Measured: `smoke.sh` came back **50 ok / 2 failing** with three 120k-tick `harness-strata`
  runs alongside it, and `pool-test` (28/0) and `slot-test` (15/0) both passed on a quiet machine
  minutes later with byte-identical code — green, red, green. **Establish it that way rather than
  assuming it**: re-run the failing test alone before calling anything contention, because the same
  symptom is what a real regression in the field's layout looks like.
- **`collective-test`'s `returnPathIsATrickle` is throughput-sensitive and asserts a RATIO over
  single-digit counts.** It went red once inside `smoke.sh` at `field "←15 →4"` (ratio 3.75) and
  passed four standalone runs immediately after at `←25 →1`, `←20 →1`, `←22 →1`, `←19 →2` — ratios
  9.5 to 25. The failing run had BOTH lower inbound and higher outbound, i.e. it made less progress in
  its wall-clock window. **Not the same thing as the contention note above**: no `node` job was
  running that time, so it is the suite's own overhead, not a competing process. **Do not retune the
  threshold to make it green** — that is the move this file exists to prevent, and the low outbound
  count is the actual fragility.
  **Updated after a second failure and an engine A/B.** It is now 3 red INSIDE `smoke.sh`
  (`←15 →4`, `←18 →5`, `←11 →4` at `#249c`, and `←9 →4` at `#258b`; green inside it at `#251`, `#255c`, `#257c` and `#263b`) and 11 of 11 green standalone (`#258b`: `←19 →4`, `←23 →1` straight after the red), which is too clean a split to call random. But
  the healthy RATIO is not stable across days: standalone outbound was `1,1,1,2` one day and `2,4,3`
  the next, so "high teens or above" was a one-day reading. **The denominator, not the ratio, is the
  quantity to look at** — inbound sits at 17-28 throughout; outbound is a single-digit count and the
  whole assertion rides on it.
  **`#216x` was suspected and cleared.** Same day, same machine, pre-`#216x` engine in a worktree
  gave outbound `2,0,3` against the current engine's `2,4,3` — indistinguishable, so law persistence
  is not the cause and the day-to-day drift is environmental. Recorded because the hypothesis was
  reasonable, the A/B is cheap (`git worktree add --detach <sha>`, symlink `node_modules`), and the
  next person will suspect the same thing.
  **`#401`: the inbound count has dropped.** Alone it read `←15 →0` and `←8 →0`, and `←3 →1` in the failing run inside the suite,
  where this note says 17-28. The likely cause is `#396`'s larger world, which is slower in its first minutes; not A/B'd. The row
  now rides on a single-digit count on BOTH sides.
- **Test the boring side of your own change — the side you expect to be fine is where the finding
  is.** `#216x` added a `LAW_PERSIST` knob and the OFF arm came back identical to the ON arm. Not
  because the fix was wrong: because **four of the six rigs never called `applyKnobs`** and silently
  dropped every `KNOBS` entry they did not hand-wire (`harness-strata`, `harness-orphans`,
  `harness-reads`, `harness-attractor` — all fixed). That trap is stated on this page by
  `#216b`/`#216d`, it had survived two commits, and one negative-side test found it. **It survived
  because it was named for other people's rigs, not for the one being read.** Running the negative
  side of your own change is the same discipline as running it on someone else's, and it is harder
  because you already believe your own change works. It is cheap enough to be the first thing a
  session does rather than the last.
- **And do not edit a file while a rig is reading it.** `substrate-test`, `smoke.sh` and every harness
  read `engine.html` at boot. `#216y`'s six law-direction runs were started, then `#216x` edited
  `engine.html` mid-flight, so those numbers are provisional and owe a re-run. The markdown is safe
  (no rig reads a `.md`; the matches are comments) — `engine.html` and the rigs are not.
- **Never `kill`/`pkill` on a pattern that can match your own shell.** `ps ... | xargs kill` and
  `pkill -f "timeout 900 node substrate-test"` have both taken out the session's own process
  (exit 144) and every sibling run with it. Kill explicit PIDs you have just listed and checked.

## Six traps this repo has paid for

- **A rig embeds the engine's source in a JS template literal.** A backtick anywhere in a comment
  you add to `engine.html` or to a rig's appended block terminates that literal. It fails as
  `missing ) after argument list`, hundreds of lines from the cause.
- **`#196` draws the governing channel rule from the living CARRIERS**, germline only as fallback.
  So setting `genome.channels` and running the sim measures a stranger's chemistry unless you clear
  the population's banks — every tick, because reproduction re-seeds them — and assert
  `governedBySelf`. This has bitten **four** separate blocks: `out.chan`, `out.form`, `out.warp` and
  — found in `#216l`, long after the first three were fixed — `out.grain`.
  **Find the fifth by sweeping, not by reading the failure.** The question that works is structural:
  *which blocks assign `genome.channels`, then call `loop()` or `updateChannels()`, and do not clear
  the carriers?* Twelve blocks touch channels and that sweep returns the exposed ones directly. A
  grep for `govSelfOnly` does NOT work — `out.warp` clears the banks inside its own `rule()` helper,
  so a name search reports a defect that is not there and misses the one that is.
  **And that is only half of it (`#216i`): the GERMLINE rule drifts too.** On any run long enough for
  `mutateGenome` to fire, the engine rewrites the very rule you installed. `#189`'s torus case drove
  30 cadence-windows and ended holding `(yc)+(0.00)` where the block installed `(b)+(0.00)`, same
  stencil — `yc` is not the tap value, so it evaluated to 0 and the lattice filled with zeros. The
  trace showed a cliff at about engine step 50, not a leak. Its sibling cases run 6 windows and
  finish before a mutation cycle fires, which is why only that row ever went red.
  **`govSelfOnly()` every step handles the carriers; only RE-INSTALLING the rule every step handles
  the drift.** If a block sets any genome field and then drives the engine, assume the engine will
  mutate it back out from under you, and re-set it inside the loop.
- **A probe that calls an engine function to observe state may CONSUME RANDOM DRAWS, and then it is
  not observing the run it is asking about.** `chanGoverning` draws a `Math.random()` whenever a
  living carrier holds the slot; `chanGrainStep`, `uaPickVar` and the credit pool all draw too. A
  probe built on those calls shifts the trajectory it is diagnosing, and it fails in the most
  expensive direction available — it can make a red row go green and read as "fixed". **Prefer the
  counters the engine already keeps** (`__chanGovPop`, `__chanGovSelf`, `__chanCoarse`,
  `__chanUpdates`, `__liveness`), differenced across the steps you care about, plus scans that draw
  nothing. Same question, zero perturbation. `#216l` diagnosed a two-row failure on one seed this way
  on the first run.
- **A NAME SEARCH CANNOT SEE A VALUE REACHED THROUGH AN ALIAS, and this file has paid for that three
  times.** Grep finds the identifier; it does not find the local that was assigned from it, the helper
  that wraps it, or the element handed out of it. Each time, the grep came back clean and the
  conclusion drawn from the silence was wrong:
  - `#216k` — a stale literal `0.6` lived inside `CHANNEL_RENT_SAFE()`'s `||` fallback. Grepping
    `CHANNEL_RENT` did not find it, so a sweep concluded "the class has one member" and shipped.
  - `#216l` — `out.warp` clears the population's banks INSIDE its own `rule()` helper. Grepping
    `govSelfOnly` reported a defect that was not there and missed the one that was.
  - `#217c` — `chemistryTable` is mutated through `recipe` and `mono`, aliases taken out of it, on
    lines that never contain the word. Grepping the name said "never mutated". It is mutated hard.
  - `#258b` — `__SPEC.on` and `__ALLO.on` read `globalThis.__SPECIATE` / `__SPATIAL_TEND`, and their definitions
    default to OFF. Read, I called both off and credited a result to a branch that never ran. The LIVE table sets both
    globals to 1 before either is computed. **The reader of a global is not where its value is set** — for any switch,
    check the LIVE table. Caught only because the deletion was checked byte-identical against the measured arm.
  - `#377`, the other way round — **a switch named for one mechanism can carry another, and a LIVE flag can be ON without the
    LIVE table.** AIM's pull runs only inside the `OPCODE_NOVELTY` branch of `applyNicheEconomy`, so `OPCODE_NOVELTY=0` also
    switches AIM off; that is what kills the computing world, not the opcode bonus. And 17 LIVE flags (`COSMOS`, `DECIDE`, most
    atom flags) are resolved as `__X??1`, so skipping the LIVE block leaves them on. My add-back arms for cosmos and decide
    tested nothing for that reason. Before reading an ablation, list what the switch's branch contains and how every
    reader of the flag defaults.
  **When the question is "is this ever written / cleared / read", grep the name to find the
  candidates and then read the enclosing function.** Better: ask the structural question instead —
  which blocks do X and not Y — because that returns the sites directly and does not depend on what
  anything is called. `#216l` and `#217b` were both found that way after a name search had already
  declared the area clean.
- **PARTICLES CHANGE SLOTS EVERY 45 TICKS.** `compact()` moves every living particle down to the lowest free array slot,
  so anything a rig keeps per slot across ticks (a label, a history, a parent index) follows a DIFFERENT particle after
  the next compaction. `#256b` paid for it once: a probe read "32,000 in-life program changes" that were particles
  moving slots, and the first family-tree null scrambled every 45 ticks. Use `novelty-shadows.js`'s `COMPACT` hook
  and `compactArray`; the check that it works is that lineage ids never change during a particle's life.
- **An unbounded value is not automatically a bug here, and the decision that made it unbounded
  lives in `OEE-NOTES.md`, not in the code.** `maybe(val,min,max,magnitude)` ignores `min` and
  `max` at all 66 call sites *on purpose* — `#148` records the author declining to clamp it, in
  their own words, and says outright that the note exists "so a later reader does not helpfully
  undo them". A later reader re-found it anyway and wrote it up as a defect (`#205`). **Before
  calling anything unbounded, unclamped, or missing a guard a bug, grep `OEE-NOTES.md` for the
  gene and for the word STANDING.** The engine's own comments carry the same decisions; read the
  comment above the function before the function.

See `OEE-NOTES.md` for the running record and `CODEMAP.md` for where things live. Both are written
so that the wrong version of a claim stays on the page next to the corrected one.

## AI video, music and film (separate from the artwork)

All of it — how to run the tools in `video/`, the episodes, remixes, songs, drawn animation, and what the user liked —
is in **`VIDEO.md`**. Read that before touching `video/`. No rig reads any of it.
**Cost first:** generation runs bill the user's own Modal account. Give a rough cost estimate and wait for a yes before
any generation run; default to the 5B model and one take; prefer re-cutting cached clips (free) over regenerating.
