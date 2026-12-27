#!/bin/bash
# #836 N15 (measuring session): the one reading at leg 12. (a) ask-read.js + decide2.py at leg 12 against leg 5; (b) held at every leg 5-12 with the fast reader (ask-sim + ask-kinds, checked equal to ask-read on two leg-5 saves); (c) cost and size at leg 12.
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n735; O=lab/port/out-733/N15; ls $O/leg12.done >/dev/null || exit 1
for L in 5 6 7 8 9 10 11 12; do for f in $H/[AB]-L$L-*.json; do REF=$H/start/S- LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/claude-0/s/960616844022/scratchpad/k- PATCH=lab/port/ask-kinds.js TASK_ASKWIN=0 TASKS=1 TASK_N0=8 TASK_NMAX=8 node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-734/w12.html $f 2>/dev/null | tail -1 | python3 -c "import sys,json; o=json.loads(sys.stdin.read()); o['f']='$(basename $f .json)'; print(json.dumps(o))"; done; done > $O/fast-legs.jsonl
ls $H/[AB]-L12-*.json | OWN=0 REF=$H/start/S- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/read-leg12.jsonl
node lab/port/out-704/asksize.js $H/[AB]-L12-*.json > $O/size12.txt
: > $O/cost12.txt; for f in $H/[AB]-L12-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-733/xA.html || echo lab/port/out-733/xD.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost12.txt 2>&1; done
echo read12 done
