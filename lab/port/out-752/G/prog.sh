#!/bin/bash
# #752 progress reading at a reading leg (L): ask-kinds.js on the three saves, own lists, KEYS written (for line 2's union). Between legs only; finished parts kept. bash prog.sh L
cd /home/user/selection-is-clean. || exit 1; L=$1; H=/home/user/n753/saves; O=lab/port/out-752/G/r; E=lab/port/out-752/x756.html; mkdir -p $O /home/user/n753/keys; export TASKS=1 TASK_N0=8 TASK_NMAX=8 H O E
rd(){ [ -s $O/$1.json ] || { KEYS=/home/user/n753/keys/$1.keys.json LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js $E $H/$1.json 2>/dev/null | grep '^{' > $O/$1.tmp && [ -s $O/$1.tmp ] && mv $O/$1.tmp $O/$1.json; rm -f /tmp/k$1-*; }; }; export -f rd
t0=$(date +%s); echo "${US:-L$L-collective L$L-u0 L$L-u1}" | tr ' ' '\n' | xargs -P3 -I{} bash -c 'rd {}'; echo "prog L$L $(( $(date +%s)-t0 )) s" >> $O/timing.txt
for u in collective u0 u1; do python3 -c "import json,sys; j=json.load(open(sys.argv[1])); print(sys.argv[2],'kindsNew',j['kindsNew'],'held',j['held'],'common',j['common'],'sum',j['sum'],'alive',j['alive'],'ni',j['ni'])" $O/L$L-$u.json L$L-$u; done
