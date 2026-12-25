# #711 — THE CIRCUITS' GERMLINE (engine; registered 25 Dec 08:08 UTC, before any run)
A phone universe that dies out sows itself again from its genome, but #704's inherited circuits started over from four instructions (#710's F7, B's u1, leg 5). `x-seed.html`: a creature with no parent starts from the most able circuit of the last look.
1. SAME WORLD: digests unchanged (f9d43fa9, f828ee74, f1990f64).
2. IT COMES BACK: F7's arm A after leg 5 (today's circuits), three universes, 250 ticks, then every creature but three dead, then 1,200 ticks: things held a creature at least 0.8x what they were before, in all three; the engine before (`TASK_ASKSEED=0`) shown beside it.
3. substrate-test and no-error rigs pass.
All: ships. 2 fails: find why, once. This keeps what was built; it is no evidence about growth.

**Line 2 as first written tested nothing** (three survivors refill the world from their own circuits, with the fix and without: `kill-*.txt`, first set, held 36-42 throughout in all four runs). Amended before the second set: at tick 600 EVERY creature dies, so the engine's own extinction and reseed run. The bar is the same.

## Lines 1 and 2 hold (25 Dec 08:35 UTC)
3. `substrate-test` 264/0 at TICKS 40, FOUND=0 and 900; `noerror-test`, `browser-test`, `open-save-test` 6/6 pass; `reach-test` 19 of 20 as before (#178 row, known). SHIPPED, engine d08c7ff93235.
Every creature dead at tick 600, the engine's own reseed: things held a creature before and 150 ticks after 39.2 / 42.6, 27.1 / 29.1, 40.1 / 42.4 with the germline; 40.1 / **0.9** without. Digests f9d43fa9, f828ee74, f1990f64 unchanged.
