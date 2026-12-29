#!/bin/bash
# #750: HOW FAR DOES THE SHIPPED ENGINE GO? Its circuits alone (ask-sim.js), leg after leg from F27's B at leg 5, resumed until the time is up.  bash far.sh UNIVERSE LEGS CORE   (saves of every fifth leg are kept)
cd "$(dirname "$0")/../../.."; U=$1; D=/home/user/far; T0=$(date +%s); export TASK_N0=8 TASK_NMAX=8 TASKS=1 BURST=45 ASKERS=${ASKERS:-1} TICKS=${TICKS:-1530}; L=$(ls $D | sed -n "s/^\([0-9]*\)-$U.json$/\1/p" | sort -n | tail -1); L=${L:-0}
while [ $L -lt $2 ] && [ $(( $(date +%s)-T0 )) -lt ${MAX:-1380} ]; do S=$D/$L-$U.json; [ $L = 0 ] && S=/home/user/f750/B-L5-$U.json; N=$((L+1)); SEED=$((N*31)) LEGS=1 OUT=$D/t$U- taskset -c $3 node --max-old-space-size=6000 lab/port/ask-sim.js engine.html $S 2>> $D/log-$U.txt || exit 1
 mv $D/t$U-1-$U.json $D/$N-$U.json; [ $((L%5)) -ne 0 ] && rm -f $D/$L-$U.json; L=$N; echo "leg $L $(stat -c %s $D/$L-$U.json) bytes $(gzip -1c $D/$L-$U.json | wc -c) gz" >> $D/log-$U.txt; done; tail -2 $D/log-$U.txt | cut -c1-400
