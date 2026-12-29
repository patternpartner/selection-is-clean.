#!/bin/bash
# out-838b: ask-kinds.js in the shipped engine on every kept save (finished parts kept), pinned to cores 2,3 so a running leg on 0,1 is not touched.  bash read.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n738; O=lab/port/out-838b/r; mkdir -p $O; export TASKS=1 TASK_N0=8 TASK_NMAX=8 TASK_ASKNMAX=16 H O
rd(){ [ -s $O/$1.json ] || { LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/claude-0/s/960616844022/scratchpad/q$1- PATCH=lab/port/ask-kinds.js REF=/home/user/n737/S-L0- taskset -c 0,1 node --max-old-space-size=5000 lab/port/ask-sim.js engine.html $H/$1.json 2>/dev/null | grep '^{' | tail -1 > $O/$1.tmpR && [ -s $O/$1.tmpR ] && mv $O/$1.tmpR $O/$1.json; rm -f /tmp/claude-0/s/960616844022/scratchpad/q$1-*; }; }; export -f rd
ls -r $H/B-L*-*.json | xargs -n1 basename -s .json | xargs -P2 -I{} bash -c 'rd {}'; ls $O/*.json | wc -l
