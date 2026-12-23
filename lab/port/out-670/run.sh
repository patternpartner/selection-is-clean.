#!/bin/bash
# #670 node design: refusal at a quarter of noise (TASK_ZREFUSE=25) against the shipped world, phone-like opening world to 8 inputs, 4,000 ticks, SEED 11-13, timed.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-670
one(){ f=$O/$1.json; [ -s $f ] && return; shift; s=$(date +%s.%N); env TASKS=1 TASK_NMAX=8 TICKS=4000 "$@" timeout 1600 node lab/port/digest.js 2>/dev/null | tail -1 > $f.tmp; e=$(date +%s.%N); echo "{\"secs\":$(echo "$e - $s" | bc)}" >> $f.tmp; mv $f.tmp $f; }
one off11 SEED=11 & one on11 SEED=11 TASK_ZREFUSE=25 & one off12 SEED=12 & one on12 SEED=12 TASK_ZREFUSE=25 & wait
one off13 SEED=13 & one on13 SEED=13 TASK_ZREFUSE=25 & wait; echo done
