# #644 design: a population held under the array (TASK_POPMAX)
Measured cause: #416 shipped K=100 when it held a field at about half the creatures (1.26x the finds, 2.6x the ticks), and #456 lost
0.61 when K drifted to 1.7x the creatures. Since the payment lifts income overflows the store (#529, 97%), and universes sit at ~1,700
of 1,800 slots in every regime (fresh, mature, phone): the price no longer holds the population. TASK_POPMAX refuses ranked births
above n living.
Design pairs (one each, alone, engine sha recorded): mature 12-input from sw601/prof (A shipped, B `#arms=TASK_POPMAX:900`, 1,200 s)
and phone `#long` from ph-prof (B = engine copy with default 900, 1,200 s).
Decisions written before: B/A on S >= 1.10 with the count at grade >= 255 >= 0.95 in either regime -> register a decision set there.
Both under 1.00 -> null, knob removed. Otherwise one more design pair at 1,200.

## Design results (both pairs alone, same host, 1,200 s, engine e786a419cacb + knob)
- **Mature 12-input (sw601):** B/A S 1.074 (last 10 minutes 1.064), ticks 1.57x, z255 1.175. Creatures 1,679 against 900:
  new functions per creature-tick about 1.27x, creature-ticks 0.85x.
- **Phone `#long` (ph-prof):** B/A S **0.856** in all, but rising every mark (0.42 at 3 minutes, 0.80 at 18) and **1.448 in the last 10
  minutes**; z255 2.54; ticks 1.19x. The first minutes are the population falling from ~1,700 to 900 (births stop until it does).
By the rule above: neither regime reaches 1.10 on the total, mature is above 1.00 -> one more design pair at 1,200. Run on the phone
(where the late signal is largest), B = engine copy with default 1,200, against p-a (same start state).
Next decision, written before p-c: whichever cap has the larger last-10-minute B/A on the phone, provided its total S is >= 0.90 of A,
goes to a registered decision set on that cap (late window primary, total and z255 guards, mature and phone). If neither cap has total
>= 0.90, the set is registered for 900 on 40-minute chained runs (two legs), so the transient is a fifth of the window, not half.
