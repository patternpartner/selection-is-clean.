#!/bin/bash
# #784's readings of a kept save (the day claim's reader): what is made in common, its kinds to a file of keys. Resumable; two at a time on cores 2,3.   LEGS="4 8 12 16" bash lab/port/out-784/kinds.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-784 D=/home/user/h784 TASKS=1 TASK_N0=8 TASK_NMAX=8
one(){ l=$1; u=$2; [ -s $O/r/L$l-$u.json ] && exit 0; s=$(date +%s); TASK_ASKKEEP=0 KEYS=$D/keys/L$l-$u.txt LEGS=1 TICKS=0 RELOAD=0 OUT=$D/keys/o$l-$u- PATCH=lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $X $D/saves/L$l-$u.json 2>$D/keys/e$l-$u.txt | grep '^{' > $D/keys/$l-$u.tmp; [ -s $D/keys/$l-$u.tmp ] && mv $D/keys/$l-$u.tmp $O/r/L$l-$u.json; echo "$l $u $(($(date +%s)-s))s $(date -u +%T)"; }; export -f one; export X=${X:-$D/x.html}
for l in $LEGS; do for u in u0 collective u1; do echo "$l $u"; done; done | taskset -c 2,3 xargs -P2 -L1 bash -c 'one $0 $1'
