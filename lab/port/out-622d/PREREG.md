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
