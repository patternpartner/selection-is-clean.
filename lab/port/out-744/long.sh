#!/bin/bash
# bash long.sh ARM UNIVERSE LEGS   goes on from the last leg written in $S/long/ARM-<leg>-UNIVERSE.json; each leg is its own process, so a killed job loses one leg
cd "$(dirname $0)/../../.."; S=/tmp/claude-0/s/325846013040/scratchpad; D=$S/long; mkdir -p $D; A=$1 U=$2; export TASKS=1 TASK_N0=8 TASK_NMAX=8 BURST=45 TICKS=1530 LEGS=1 RELOAD=0; E=engine.html; [ $A = f ] && { E=lab/port/out-744/xD.html; export TASK_ASKNMAX=200 TASK_ASKASZ=100 TASK_ASKPAYN=4; }
for q in $(seq $3); do L=$(ls $D/$A-*-$U.json 2>/dev/null | sed "s/.*\/$A-\([0-9]*\)-.*/\1/" | sort -n | tail -1); I=$D/$A-$L-$U.json; [ -z "$L" ] && L=0 && I=/home/user/f734/B-L5-$U.json; N=$((L+1)); [ $N -gt 45 ] && break; mkdir -p $D/t-$A-$U
  SEED=$N OUT=$D/t-$A-$U/ timeout 900 node lab/port/ask-sim.js $E $I > $D/t-$A-$U/log 2>&1 || { echo "$A $U leg $N FAILED"; tail -3 $D/t-$A-$U/log; break; }; grep -q "not restored" $D/t-$A-$U/log && { echo "$A $U leg $N LOST ITS ASKS"; break; }
  mv $D/t-$A-$U/1-$U.json $D/$A-$N-$U.json; echo "$N $(grep -o '{.*' $D/t-$A-$U/log)" >> lab/port/out-744/long-$A-$U.txt; [ $((L%15)) != 0 ] && rm -f $I; done; tail -1 lab/port/out-744/long-$A-$U.txt | cut -c1-160
