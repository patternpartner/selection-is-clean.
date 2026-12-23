#!/bin/bash
# #673 controls. echo: a READ returns the reader's OWN last published word, no ground (hears only itself). far: a READ asks a hashed random
# living creature instead of the nearest in the sector (hears strangers), ground on. Usage: bash run2.sh phone|desk
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-673; W=$1; X=''; [ $W = phone ] && X='TASK_NMAX=8'
one(){ f=$O/$W-$1-s$2.json; [ -s $f ] && return; G=''; [ $1 = echo ] && G='TASK_GROUND=0'
  s=$(date +%s.%N); env TASKS=1 SEED=$2 TICKS=3000 $X INDEX=$O/x-$1.html $G timeout 1500 node lab/port/digest.js 2>/dev/null | tail -1 > $f.tmp; e=$(date +%s.%N); echo "{\"secs\":$(echo "$e - $s" | bc)}" >> $f.tmp; mv $f.tmp $f; }
for a in echo far; do for s in 11 12 13; do one $a $s & done; wait; done; echo done
