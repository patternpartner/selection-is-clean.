# #528 - A LAW ON PROBATION SURVIVES A RELOAD; A LAW NEVER JUDGED DOES NOT (`LAW_TRIALSAVE`)

**The finding.** #553 (the measuring session's night on #524's engine) found the field's late loss is 1-3 of 27 universes that halve
in 2-3 minutes with their income intact and never regrow. #527's counters and a node probe (`probe-life.js`, seed 2 of six 12-input
worlds over 12,000 ticks) showed the mechanism: births stop (848 -> 409 -> 622 -> 0 per 200 ticks, refused births 0 -> ~100), age deaths
run on at their usual ~750, starvation and predation stay negligible, mean store normal. The birth price jumped from 4.32 to 9.25 at
tick ~5,720 with the population unchanged: the cosmos (`attemptLawMutation`, #183) proposed `BIRTH_ENERGY_COST` 0.25 -> 0.624. In node
the trial was judged after its 4,000-tick probation and REVERTED (tick 9,707; population back to 1,666).
In a field it is not judged. #216x saves law values but not the trial on probation, so a reload leaves the proposal in force with no
verdict to come. A trial needs ~5,300 ticks from a boot (35-45 minutes of a mature field) and a chained field reloads every 25 minutes.
In #516's 151-minute chained field (`wf2-wfix`), all 27 universes hold an EMPTY verdict log while laws have moved in most of them, and
its two depleted universes hold `BIRTH_ENERGY_COST` 1.382 and 0.726; the healthy ones read 0.25 (one 0.01).

**The change.** (1) The trial is saved (`LAWT`) and resumed on load with its elapsed ticks, baseline and running sum. (2) On load, a law
away from its declared default that the saved record never KEPT, and that is not the resumed trial, returns to its default.
`LAW_TRIALSAVE=0` restores the old save and load exactly. A running world is byte-identical (digest `b1632060`). **This changes saved
universes on reload** (item 6 of the template): in a field, nearly every moved law was never judged, so nearly every moved law in
every universe returns to its default at the next reload, and the depleted universes get the default birth price back.
Tests: `lab/port/law-save-test.js` 6/6 on, 3 failing off (the old behaviour); substrate 264/0 at 40; open-save-test 6/6; pop-test 11/11.

**Design.** Mature restarts as #524-#526: copies of #516's wf2-wfix field, alone, port 8962, 1,300 s, union from its chain, base arm
inside the set, one host (`6.18.44-fc-v1300`; a restart onto another host voids the runs after it). A = `LAW_TRIALSAVE` default 0; B =
the engine as committed. Order A1 B1 B2 A2 A3 B3. Measure: distinct functions added; reported beside it: universes under 1,000 alive at
the end, ticks.

**Rule.** This is a repair of a judge that never ran, so it is held to NOT WORSE, not to a gain: **SHIP** if mean(B) >= 0.96 x mean(A)
(the design resolves about 4%). Otherwise the knob stays and the default is not changed, and the long-horizon question goes to a night.
The long horizon is the reason for the change (no universe stays depleted for hours), and 22 minutes cannot show it; a night on the
shipped engine by the measuring session reports depletion against #553 and #554, descriptively.
