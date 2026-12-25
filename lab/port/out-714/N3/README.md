# #815 (measuring session): #714's pair N3 — registered by the engine session in `../PREREG.md` (14:00 UTC 25 Dec, before any leg); pooled with its F9 and ruled once at leg 5.
x-A (52f8a40f1c3b, main's engine) beside x-B (70073340339c, TASK_ASKRG 4), two fresh `#long` fields, two cores each, swapped each leg, five legs, `../read.js` each leg, `../table.py` for the summary. Script `run.sh`.
Raised with the engine session before leg 1 (its request to read the reader critically): list capacity (B has four 512-slot ask lists against A's one, and read.js counts only listed functions), home/away partly by construction
(each region's list is grown from its own creatures), and a list-free guard plus a shuffled-region null, to be read by `read-guard.js` on both pairs' saves.
