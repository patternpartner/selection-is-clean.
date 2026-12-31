#!/bin/bash
# #752 G's readings at a reading leg N (24, 32, ...), one stage per leg boundary; finished parts kept.  bash readN.sh N STAGE   (STAGE: l = lines.js N against N-8, then gen.js)
cd /home/user/selection-is-clean. || exit 1; N=$1; S=$2; P=$((N-8)); O=lab/port/out-752/G/r$N; T=/tmp/claude-0/s/960616844022/scratchpad; mkdir -p $O; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O T N P
li(){ [ -s $O/lines-$1.json ] || { EARLY=/home/user/n753/saves/L$P-$1.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/l$1- PATCH=lab/port/out-752/lines.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-752/x768.html /home/user/n753/saves/L$N-$1.json 2>$O/lines-$1.err | grep '^{' > $O/lines-$1.tmp; [ -s $O/lines-$1.tmp ] && mv $O/lines-$1.tmp $O/lines-$1.json; rm -f $T/l$1-*; }; }; export -f li
t0=$(date +%s)
case $S in
 l) echo "collective u0 u1" | tr ' ' '\n' | xargs -P${P3:-1} -I{} bash -c "li {}"; node --max-old-space-size=3000 lab/port/out-752/gen.js /home/user/n753/saves/L$N-*.json > $O/gen.txt; grep -h kEff $O/lines-*.err | grep -o '{.*}' > $O/kin.txt;;
esac
echo "stage $S $(( $(date +%s)-t0 )) s" >> $O/timing.txt; cat $O/lines-*.json $O/gen.txt
