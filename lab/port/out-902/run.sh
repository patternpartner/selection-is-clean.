#!/bin/bash
# #902: resumable, both universes at once on cores 2,3; a job stops starting legs after MAXS seconds.   bash lab/port/out-902/run.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-902 D=/home/user/s902 TASKS=1 TASK_N0=8 TASK_NMAX=8 T0=$(date +%s)
rd(){ u=$1; n=$2; [ -s $O/r/$n-$u.json ] && return; TASK_ASKKEEP=0 KEYS=$D/keys-$n-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$D/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js $D/x.html $D/50000-cur-$u.json 2>/dev/null | grep '^{' > $D/r-$u.tmp; [ -s $D/r-$u.tmp ] && [ -s $D/keys-$n-$u.json ] || { echo "FAIL read $u $n"; exit 1; }; mv $D/r-$u.tmp $O/r/$n-$u.json; }
one(){ u=$1; G=$O/$u.log; F=$D/50000-cur-$u.json; touch $G; while :; do n=$(( 10 + $(wc -l < $G) )); [ $((n%10)) = 0 ] && rd $u $n; [ $n -ge 250 ] && { echo "$u ALL"; exit 0; }; [ $(( $(date +%s) - T0 )) -gt ${MAXS:-1560} ] && exit 0; n=$((n+1))
 SEED=$((1000+n)) TASK_ASKKEEP=50000 LEGS=1 TICKS=1530 BURST=45 OUT=$D/next node --max-old-space-size=5000 lab/port/ask-sim.js $D/x.html $F 2> $D/$u.err; [ -s $D/next1-$u.json ] || { echo "FAIL $u $n"; exit 1; }; mv $D/next1-$u.json $F; grep '{' $D/$u.err | tail -n 1 >> $G; done; }; export -f one rd
mkdir -p $O/r; printf 'u0\ncollective\n' | taskset -c 2,3 xargs -P2 -I{} bash -c 'one {}'; wc -l $O/*.log
