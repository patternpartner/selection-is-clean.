#!/bin/bash
# #661b: op-4 planted reader (through the 0.0015 scaling) on all six seed-worlds, and value traces of the evolved readers.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-661
J=("intact 3 0 T" "intact 2 1 T" "intact 3 1 T"); for w in 0 1; do for s in 1 2 3; do J+=("iplant4 $s $w -" "splant4 $s $w -"); done; done
run(){ set -- $1; f=$O/r-$1-$2-w$3$([ $4 = T ] && echo -trace).json; [ -s $f ] && return; E="ARM=$1 SEED=$2 TICKS=3000"; [ $3 = 1 ] && E="$E TASKS=1"; [ $4 = T ] && E="$E TRACE=1"; env $E timeout 1500 node $O/reflex.js > $f.tmp 2>/dev/null; [ -s $f.tmp ] && mv $f.tmp $f; }
n=0; for j in "${J[@]}"; do run "$j" & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait; echo batch2-done
