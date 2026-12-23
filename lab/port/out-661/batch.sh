#!/bin/bash
# #661 batch: 4 at a time, skips finished runs. r-<arm>-<seed>-w<tasks>.json
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-661
J=(); for w in 0 1; do for s in 1 2 3; do for a in intact sever shuf iplant splant; do J+=("$a $s $w"); done; done; J+=("ifill 1 $w" "sfill 1 $w"); done
run(){ set -- $1; f=$O/r-$1-$2-w$3.json; [ -s $f ] && return; if [ $3 = 1 ]; then ARM=$1 SEED=$2 TICKS=3000 TASKS=1 timeout 1500 node $O/reflex.js > $f.tmp 2>/dev/null; else ARM=$1 SEED=$2 TICKS=3000 timeout 1500 node $O/reflex.js > $f.tmp 2>/dev/null; fi; [ -s $f.tmp ] && mv $f.tmp $f; }
n=0; for j in "${J[@]}"; do run "$j" & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait; echo batch-done
