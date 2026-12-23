#!/bin/bash
# one run: one.sh <phone|desk>-<arm>-<seed>  (skips finished; TICKS 3000)
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-673; IFS=- read W A S <<< "$1"; f=$O/$W-$A-s$S.json; [ -s $f ] && exit 0
E=(TASKS=1 SEED=$S TICKS=3000); [ $W = phone ] && E+=(TASK_NMAX=8)
case $A in ground) E+=(INDEX=$O/x-deaf.html);; deaf) E+=(INDEX=$O/x-deaf.html TASK_GROUND=0);; echo) E+=(INDEX=$O/x-echo.html TASK_GROUND=0);; far) E+=(INDEX=$O/x-far.html);; esac
s=$(date +%s); env "${E[@]}" timeout 1500 node lab/port/digest.js 2>/dev/null | tail -1 > $f.tmp; echo "{\"secs\":$(( $(date +%s) - s ))}" >> $f.tmp; mv $f.tmp $f
