# #659 design: the value rule in a MATURE 12-input field, and a second, lower line at 11+ inputs

#658b shipped TASK_ZREFUSE 50 on fresh fields judged at 63-84 minutes, where universes held 8-10 inputs. A mature field sits at 12, where
half of a coin-flip's grade is 1,904: the grade search runs to 1,904 for every new function, and #657 (node, 12 inputs, 3 seeds) found it
dearer per tick (1.19x) and a quarter line (952) better on 3 of 3 seeds per CPU-second (1.47, 2.06, 1.54x). New knob `TASK_ZREFUSEW`
(percent for functions of span >= `TASK_ZRWM`, 11; 0 = TASK_ZREFUSE's line; byte-identical off: TASKS c1e71539, 12-input 03137c5f,
8-input 1cd4ca31; on: 12-input bebdda5c).

Arms, each a restart of /home/user/sw601/prof (a mature field at 12 inputs, from #565's end state), alone on the box, 1,300 s:
A = shipped (50 everywhere), B = 50 below 11 inputs and 25 at 11-12, C = the world before #658b (TASK_ZREFUSE 0). Design: one run each.
Read: S, zLo, zQ over the run, ticks, alive. Decisions:
- C ahead of A on zQ or S by more than ~10% (one run each): the shipped rule costs at the ceiling; register a mature set A vs C.
- B ahead of A on zQ per run by > 10% with S not behind 0.9: register a mature set A vs B.
- Otherwise record and move on.
