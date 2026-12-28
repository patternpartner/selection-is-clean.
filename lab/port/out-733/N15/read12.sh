#!/bin/bash
# #836 N15 (measuring session): the one reading at leg 12, in resumable parts (finished parts are kept).  bash read12.sh fast | main
# fast: held etc. at every leg 5-12 with the fast reader (ask-sim + ask-kinds, checked equal to ask-read on two leg-5 saves)
# main: (a) ask-read.js at leg 12 (REF = the common start) and decide2.py's lines; (c) cost and size at leg 12
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n735; O=lab/port/out-733/N15; K=$O/fast; mkdir -p $K; ls $O/leg12.done >/dev/null || exit 1
fr(){ f=$1; b=$(basename $f .json); [ -s $K/$b.json ] && return; REF=$H/start/S- LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/claude-0/s/960616844022/scratchpad/k$b- PATCH=lab/port/ask-kinds.js TASK_ASKWIN=0 TASKS=1 TASK_N0=8 TASK_NMAX=8 node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-734/w12.html $f 2>/dev/null | grep '^{' | tail -1 > $K/$b.tmp && [ -s $K/$b.tmp ] && mv $K/$b.tmp $K/$b.json; rm -f /tmp/claude-0/s/960616844022/scratchpad/k$b-*; }; export -f fr; export H K
if [ "$1" = fast ]; then ls $H/[AB]-L{5,6,7,8,9,10,11,12}-*.json | xargs -P3 -I{} bash -c 'fr {}'; ls $K/*.json | wc -l; fi
if [ "$1" = main ]; then
  [ -s $O/read-leg12.jsonl ] || { ls $H/[AB]-L12-*.json | OWN=0 REF=$H/start/S- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/read-leg12.tmp && [ $(wc -l < $O/read-leg12.tmp) = 6 ] && mv $O/read-leg12.tmp $O/read-leg12.jsonl; }
  [ -s $O/size12.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L12-*.json > $O/size12.txt
  [ -s $O/cost12.txt ] || { for f in $H/[AB]-L12-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-733/xA.html || echo lab/port/out-733/xD.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js 2>&1; done > $O/cost12.tmp && mv $O/cost12.tmp $O/cost12.txt; }
  echo main done
fi
