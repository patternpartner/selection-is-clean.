#!/bin/bash
# #847b lines of descent at leg N against leg P (lines.js, as #752 line 6) and kinds (ask-kinds.js, own lists), one universe at a time. bash readL.sh N P [kinds]
cd /home/user/selection-is-clean. || exit 1; N=$1; P=$2; K=$3; O=lab/port/out-847; E=$O/x771.html; H=/home/user/n847/saves; D=$O/r$N; T=/tmp/claude-0/s/960616844022/scratchpad; mkdir -p $D /home/user/n847/keys; export TASKS=1 TASK_N0=8 TASK_NMAX=8; t0=$(date +%s)
for u in collective u0 u1; do
 [ -s $D/lines-$u-vs$P.json ] || { EARLY=$H/L$P-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/l$u- PATCH=lab/port/out-752/lines.js node --max-old-space-size=5000 lab/port/ask-sim.js $E $H/L$N-$u.json 2>$D/lines-$u-vs$P.err | grep '^{' > $D/l.tmp; [ -s $D/l.tmp ] && mv $D/l.tmp $D/lines-$u-vs$P.json; rm -f $T/l$u-*; }
 [ "$K" = kinds ] && { [ -s $D/kinds-$u.json ] || { KEYS=/home/user/n847/keys/L$N-$u.keys.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/k$u- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js $E $H/L$N-$u.json 2>/dev/null | grep '^{' > $D/k.tmp && [ -s $D/k.tmp ] && mv $D/k.tmp $D/kinds-$u.json; rm -f $T/k$u-*; }; }
done
grep -h kEff $D/lines-*-vs$P.err | grep -o '{.*}' > $D/kin-vs$P.txt; echo "readL L$N vs L$P $K $(( $(date +%s)-t0 )) s" >> $O/timing.txt
for u in collective u0 u1; do echo "$u lines: $(cut -c1-300 $D/lines-$u-vs$P.json 2>/dev/null)"; [ -s $D/kinds-$u.json ] && python3 -c "import json,sys; j=json.load(open(sys.argv[1])); print(sys.argv[2],'kindsNew',j['kindsNew'],'held',j['held'],'common',j['common'])" $D/kinds-$u.json $u; done; cat $D/kin-vs$P.txt
