#!/bin/bash
# #673: the user's deafness cut, older worlds and more seeds (node). Arms: intact (engine.html), ground (a neighbour READ always misses,
# x-deaf.html, so a READ reads only the ground), deaf (x-deaf.html with TASK_GROUND=0: nothing to hear and nothing left behind).
# World: $W (phone = TASK_NMAX 8, desk = the default 12), SEED 11-13, TICKS 3000. Usage: bash run.sh phone|desk
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-673; W=$1; X=''; [ $W = phone ] && X='TASK_NMAX=8'
one(){ f=$O/$W-$1-s$2.json; [ -s $f ] && return; E=''; G=''; [ $1 != intact ] && E="INDEX=$O/x-deaf.html"; [ $1 = deaf ] && G='TASK_GROUND=0'
  s=$(date +%s.%N); env TASKS=1 SEED=$2 TICKS=3000 $X $E $G timeout 1500 node lab/port/digest.js 2>/dev/null | tail -1 > $f.tmp; e=$(date +%s.%N); echo "{\"secs\":$(echo "$e - $s" | bc)}" >> $f.tmp; mv $f.tmp $f; }
for s in 11 12 13; do one intact $s & one ground $s & one deaf $s & wait; done; echo done
