#!/bin/bash
# #781's lines2.js (SHARE 3, checked against true descent) beside the registered lines.js, at leg N against P, one universe at a time. bash readL2.sh N P
cd /home/user/selection-is-clean. || exit 1; N=$1; P=$2; O=lab/port/out-850; E=/home/user/w850/engine.html; H=/home/user/n850/saves; D=$O/r$N; T=/tmp/claude-0/s/960616844022/scratchpad; mkdir -p $D; export TASKS=1 TASK_N0=8 TASK_NMAX=8; t0=$(date +%s)
for u in collective u0 u1; do [ -s $D/lines2-$u-vs$P.json ] && continue
 EARLY=$H/L$P-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/m$u- PATCH=/home/user/w850/lab/port/out-769/lines2.js node --max-old-space-size=5000 /home/user/w850/lab/port/ask-sim.js $E $H/L$N-$u.json 2>$D/lines2-$u-vs$P.err | grep '^{' > $D/m.tmp; [ -s $D/m.tmp ] && mv $D/m.tmp $D/lines2-$u-vs$P.json; rm -f $T/m$u-*; done
echo "readL2 L$N vs L$P $(( $(date +%s)-t0 )) s" >> $O/timing.txt; for u in collective u0 u1; do echo "$u lines2: $(cut -c1-220 $D/lines2-$u-vs$P.json 2>/dev/null)"; done
