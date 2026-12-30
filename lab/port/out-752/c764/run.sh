#!/bin/bash
# #764 check from saves: asks mastered on the LATER save's lists that were on no list of the EARLIER save, and how many of the earlier save's living already put each out.  bash run.sh EARLY LATE (save paths), engine x756
cd /home/user/selection-is-clean. || exit 1; E=lab/port/out-752/x756.html; O=lab/port/out-752/c764; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8; a=$(basename $1 .json); b=$(basename $2 .json)
for f in $1 $2; do x=$(basename $f .json); [ -s $O/m-$x.json ] || DUMP=$O/m-$x.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/m$x- PATCH=$O/mast.js node --max-old-space-size=5000 lab/port/ask-sim.js $E $f >/dev/null 2>$O/m-$x.err; rm -f $T/m$x-*; done
python3 -c "
import json,sys; A=json.load(open('$O/m-$a.json')); B=json.load(open('$O/m-$b.json'))
old=set(y for r in A['all'] for y in r); new=[y for r in B['mast'] for y in r if y not in old]
print('early look',A['look'],'late look',B['look'],'mastered late',sum(len(r) for r in B['mast']),'of them not on the early lists',len(new)); json.dump(new,open('$T/k-$b.json','w'))"
KEYSET=$T/k-$b.json DUMP=$O/d-$a-$b.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/d$a- PATCH=$O/doers.js node --max-old-space-size=5000 lab/port/ask-sim.js $E $1 >/dev/null 2>$O/d-$a-$b.err; rm -f $T/d$a-*; cat $O/d-$a-$b.json; echo
