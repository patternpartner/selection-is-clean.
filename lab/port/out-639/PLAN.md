# #639 — what a creature shows its neighbours (TASK_PUB), design
A READ copies a neighbour's last OUTPUT whatever became of it: trivial, refused, dirty or paid. Node (8 inputs, seeds 11-12, windows of 500
ticks): 11-75% of read hits return a word not in the payment table, mostly the dirt that follows each opening (34-61% of outputs dirty in
the window after an opening; dirty words are published, read and spread). At 12 inputs mature, 5%. TASK_PUB 1 publishes only paid outputs,
2 only functions new to the universe (a reader then misses more often and reads the ground). 400 ticks, 8 inputs, seed 11: PUB 2 1.70x.
Design pair (one fresh default field each, 1,200 s, alone; not a decision). What each outcome leads to:
- B/A on S >= 1.2 and z255 >= 0.9: register a decision set (fresh fields and the phone world).
- B/A < 1.0: try TASK_PUB 1 in one pair, then drop.
- between: one more pair before deciding whether to register.
