#!/bin/bash
# #901: one job = one size of one universe, resumable leg by leg.   JOBS="50000-u0 ..." bash lab/port/out-901/run.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-901 D=/home/user/s901 TASKS=1 TASK_N0=8 TASK_NMAX=8 T0=$(date +%s)
one(){ K=${1%-*}; u=${1#*-}; L=10; [ $K = 800000 ] && L=24; F=$D/$K-cur-$u.json; G=$O/$K-$u.log; [ -s $F ] || cp /home/user/h784/saves/L4-$u.json $F; touch $G
 while [ $(wc -l < $G) -lt $L ]; do [ $(( $(date +%s) - T0 )) -gt ${MAXS:-1500} ] && exit 0; n=$(( $(wc -l < $G) + 1 )); SEED=$((900+n)) TASK_ASKKEEP=$K LEGS=1 TICKS=1530 BURST=45 OUT=$D/$K-next node --max-old-space-size=5000 lab/port/ask-sim.js $D/x.html $F 2> $D/$K-$u.err; [ -s $D/$K-next1-$u.json ] || { echo "FAIL $1 $n"; exit 1; }; mv $D/$K-next1-$u.json $F; grep '{' $D/$K-$u.err | tail -n 1 >> $G; done; echo "$1 done"; }; export -f one
printf '%s\n' $JOBS | taskset -c 2,3 xargs -P2 -I{} bash -c 'one {}'; for f in $O/*.log; do echo "$f $(wc -l < $f)"; done
