# #585: a fresh default DESKTOP field through a night on #658b's engine (refused pay near noise), read against #582 (registered before leg 1)

Asked by the engine session after #658b shipped `TASK_ZREFUSE` 50 as the default where `TASK_NMAX` >= 10. That set's evidence is three fresh
field pairs to 84 minutes (zQ 4.05x / 2.11x / 2.58x, S 1.13x / 1.00x / 1.18x). The question only a night answers: **does the structured gain
hold over a night at 12 inputs, and at what cost in count?**

- **Field.** #582's design exactly: a fresh default field (27 universes), alone on the machine, engine pinned in `/home/user/night19/engine.html`
  (main `c9da0125`, sha1 `4cc396279100`, git hash-object `72d9966ee225`; digests TASKS c1e71539, 12-input 03137c5f). Run with
  `lab/port/field-night-leg.sh`, NAME=fn4, port 8962, 20 chained legs of 1,320 s, `UNION=bits`. The host is logged per leg; ticks are counted
  within each leg.
- **Comparison.** #582 (fn3, engine `f347a11a121f`, the same chaining and design, host v4990). The two runs are consecutive nights, not run
  together, so this is a before-and-after reading against one replicate, not a pair. Per real hour holds only within one host. If the host
  changes, the lines are read per tick at matched cumulative ticks (`match-fieldnight.js`), and the change is said.
- **Measures, per leg** (sums of each leg's `ev` since boot): S, zQ, zLo, zN, the mean uncapped grade, inputs held, establishment. Under ZREFUSE
  every PAID function is under half of noise, so zLo is nearly S by construction (as in #584's B arm). **zQ (a quarter of noise, a line the
  rule does not select on directly) is the structure ruler.**
- **Line 1 (structure): zQ per real hour, legs 18-20, #585 / #582.**
  - At least 1.5: the desktop default holds over a night. No change, and #658b's horizon is extended to a night.
  - Under 1.0: the gain is a transient of the first 84 minutes. I report that to the engine session, which decides on a reversal through its
    own registered test, not mine.
  - From 1.0 to 1.5: reported as a smaller lasting gain.
- **Line 2 (count guard): S per real hour, legs 18-20, #585 / #582.** At least 0.8: no count cost to report. Under 0.8: reported as a count
  cost over a night, beside line 1 (a default trading count for structure is the engine session's call).
- **Reported, not ruled:** zQ and S per leg against #582 for every leg; zQ legs 18-20 against the night's own legs 4-6; the grade as a share
  of noise (3,809 at 12 inputs); inputs held by leg (does refusing pay slow the opening?).
- **Collapse.** A universe under 1,000 creatures at a leg's final read is studied at once, with its slot-14 law trial read before anything
  is put down to the rule (#658).
