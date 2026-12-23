#!/bin/bash
# #665 design (node): the phone world's ceiling, TASK_NMAX 8 (shipped #long) against 9, now that noise is refused at every width. 3 seeds,
# 10,000 ticks, EVERY=1000 rows. Read structured and deep new functions per CPU-second over the last half (both worlds at their ceiling).
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-665
one(){ f=$O/n$1-s$2; [ -s $f.json ] && return; env TASKS=1 TASK_NMAX=$1 SEED=$2 TICKS=10000 EVERY=1000 timeout 1650 node lab/port/digest.js > $f.json 2> $f.rows; }
one 8 11 & one 9 11 & one 8 12 & wait
one 9 12 & one 8 13 & one 9 13 & wait; echo done
