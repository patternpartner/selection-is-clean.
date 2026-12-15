# #621 design: half of all opcode draws are task ops (TASK_DRAWP 50, shipped 25), on a MATURE field

Why (the measured result that predicts it): #619/#620 showed program structure (task ops per program) is what a fresh world spends its
first ~2,500 ticks building, and a founder with two more task ops found 1.73x in fresh fields. Programs hold ~6 task ops of 16; 75% of op
mutations make older VM ops. #389 (node, four inputs, three seeds) was mixed. Never run in a field. #620 was level on #long, so the
question here is the mature rate, not the fresh one.

Design pair: copies of the saved 12-input field in /home/user/sw601/prof (port 8962), each run ALONE, 1,200 s, A = engine.html at this
commit (3ef6e8995766), B = the same with TASK_DRAWP 50 (one token). Measure: the world's own count, the sum over universes of (n - boot)
at the final sample, and the same per tick. UNION=bits.
- B/A >= 1.10 on the count -> a registered mature set (three against three, A B B A B A).
- Otherwise not pursued; recorded.
