# #622 decision set: TASK_STEPX 4 with TASK_RBFULL 1, registered before the first decision run

Design (out-622/): on a mature 12-input field restart, C 149.5M against A 119.2M (1.254x), per tick 1.297x, table refusals 0.
Engines frozen in the scratch dir: A = engine.html at this commit (4f6ab1918463: STEPX 2, RBFULL 0, the shipped world); C = the same with
TASK_STEPX 4 and TASK_RBFULL 1 (two tokens). The design runs do not count.

Mature: copies of /home/user/sw601/prof (27 universes at 12 inputs, port 8962), each run ALONE, 1,200 s, order A2 C2 C3 A3 C4 A4.
Measure at the final sample: the world's own count, sum over universes of (n - boot); depth: the uncapped grade's count at >= 255
(sum of slot ev.z255 deltas, sampled 1 in 8 by the engine).
Phone guard: fresh #long fields alone, 1,200 s: LA1 LC1 LC2 LA2; distinct functions F at the final sample.

SHIP (TASK_STEPX 4, TASK_RBFULL 1 as defaults under TASKS) only if ALL of:
1. every C's count above every A's count, and mean C / mean A >= 1.10;
2. depth guard: mean z255 count C / A >= 0.90;
3. phone guard: LC1+LC2 F >= 0.95 x (LA1+LA2) F.
Otherwise defaults stay. Hosts logged per run; runs on a different host are not pooled (a host change stops the set and is reported).
Not measured by this set: fresh default fields, memory (rebuilds hold no extra arrays; the table is the same size), a night.

## Amendment: the container restarted mid-C3 and moved to another host (before any further run)
A2 (131.3M) and C2 (167.1M, 1.27x) ran on a Xeon @ 2.30GHz; C3 was killed partway (files in killed/, not counted). The new host is a
Xeon @ 2.10GHz, same kernel string. By the rule above the set stops; A2 and C2 are recorded as a partial, not pooled. The same set, the
same rule and the same frozen engines are run again in full on the new host, under the names A2h C2h C3h A3h C4h A4h and LA1h LC1h LC2h
LA2h. Only those decide. A further host change restarts it again.

## Amendment 2: a second restart moved the host again (mid-A3h); the set becomes within-host PAIRS (before any run under it)
A3h was killed partway when the container restarted onto a Xeon @ 2.30GHz (kernel v2641). Restarts now come faster than a ten-run
set takes, so a set that must stay on one host can not finish. New design, registered before its first run: the unit is a PAIR of
back-to-back runs (one A, one C) on one host. If the host of a pair's second run differs from its first, both are discarded and the pair
is rerun. Mature pairs (same restart, 1,200 s, alone): P1 = pA1 then pC1, P2 = pC2 then pA2, P3 = pA3 then pC3. #long pairs: Q1 = qA1 then
qC1, Q2 = qC2 then qA2. A2/C2 (first host), A2h/C2h/C3h (second host) and the partial A3h are reported, not counted.
SHIP only if ALL of: (1) every mature pair's count ratio C/A > 1.00, and the geometric mean of the three >= 1.10; (2) the mean of the
pairs' z255 ratios >= 0.90; (3) #long: (qC1 F + qC2 F) / (qA1 F + qA2 F) >= 0.95, each Q on one host. Otherwise defaults stay.
