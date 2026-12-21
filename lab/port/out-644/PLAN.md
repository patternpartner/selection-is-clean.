# #644 design: a population held under the array (TASK_POPMAX)
Measured cause: #416 shipped K=100 when it held a field at about half the creatures (1.26x the finds, 2.6x the ticks), and #456 lost
0.61 when K drifted to 1.7x the creatures. Since the payment lifts income overflows the store (#529, 97%), and universes sit at ~1,700
of 1,800 slots in every regime (fresh, mature, phone): the price no longer holds the population. TASK_POPMAX refuses ranked births
above n living.
Design pairs (one each, alone, engine sha recorded): mature 12-input from sw601/prof (A shipped, B `#arms=TASK_POPMAX:900`, 1,200 s)
and phone `#long` from ph-prof (B = engine copy with default 900, 1,200 s).
Decisions written before: B/A on S >= 1.10 with the count at grade >= 255 >= 0.95 in either regime -> register a decision set there.
Both under 1.00 -> null, knob removed. Otherwise one more design pair at 1,200.
