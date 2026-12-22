# #583 — THE PHONE WORLD THROUGH A NIGHT ON #652's ENGINE (TASK_PUB 0 at <= 9 inputs), against #581 (registered before leg 1)
#652 shipped `TASK_PUB` 0 for the phone world on three 22-minute pairs (structured new functions 10-15x, count 0.73-0.76x, establishment
4,210-5,707 against 8-28). This night asks whether that holds over hours. #581 (`e786a419cacb`, PUB 2, same design and host) is the reference.

- **Field.** A fresh `#long` field as #581 (`lab/port/phone-night-leg.sh`: 2 cores, DEVMEM=4, JANK=1, port 8971, UNION=bits, chained legs of
  1,320 s), engine pinned in `/home/user/pnight6/engine.html` (`da9adee5d5e9`, main `5970d41f`), NAME=pn6, 20 legs, alone, one host.
- **Measure, per leg** (each leg's `ev` since its boot, summed over universes): S, zLo (structured new functions), zN/zSum (mean uncapped
  grade against 234, a random 8-input table), establishment, ticks within the leg, per real minute (x 1/22).
- **Lines, against #581 at matched cumulative ticks** (B's legs 18-20 against #581 over the same cumulative ticks, weighted by ticks):
  1. **zLo per tick: B/A >= 3 = the #652 gain holds over a night; <= 1.5 = it fades late (reported at once to the engine session);
     between = narrows.** #581 carried no zLo counter, so A's zLo is unavailable; if so, line 1 is read as B's late zLo per tick against
     B's own legs 2-4 (>= 0.5x holds, < 0.5x fades), and said so.
  2. **S per real minute (reported):** B against #581 at matched legs; #652 measured 0.73-0.76x on 22-minute pairs.
  3. **Grade (reported):** mean uncapped grade against noise per leg (#581 sat at 0.86-0.90).
- **Collapse** as #581.

## Result (20 legs; legs 1-13 on v3140 2.30 GHz, legs 14-20 on v4990 2.10 GHz after a container restart cut leg 14, rerun from the autosave)
#581 carried no zLo counter, so line 1 is read by its registered fallback: B's late zLo per tick against B's own legs 2-4.
1. **zLo per tick, legs 18-20 against legs 2-4: 899.9 against 1,862.1 = 0.483 -> FADES** (registered: >= 0.5 holds, < 0.5 fades). Narrowly
   under the line; most of the fall is inside the baseline itself (zLo 34.6 / 10.7 / 10.3M in legs 2-4, after 125.4M in leg 1), and from leg 3
   to 20 it eases from ~10M to ~5M a leg. zQ per tick 257.2 -> 91.2.
2. **S per real minute (reported):** legs 18-20 16.0 / 16.5 / 17.0M against #581's 16.2 / 16.5 / 17.3M: level. #583's legs 14-20 ran on a
   ~9% slower host, so per minute it is level on a slower machine. #652's 0.73-0.76x first-leg count deficit is gone by leg 14.
3. **Grade (reported):** 0.44 / 0.76 / 0.86 in legs 1-3, then 0.86-0.90 every leg to 20 (#581: 0.86-0.90 from leg 2).
No collapse; 19 of 19 reloads restored all 3 universes (one leg cut by the restart, rerun); establishment 3,109 / 699 in legs 1-2, then 3-454.
