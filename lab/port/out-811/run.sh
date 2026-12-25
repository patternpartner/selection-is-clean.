#!/bin/bash
# #811(b): replays, three at a time, skipping finished ones (.ok).  bash lab/port/out-811/run.sh TAG...   TAG = C-u0, M-u0, B-u0 ...
cd /home/user/selection-is-clean./lab/port/out-811 || exit 1; mkdir -p runs
one(){ t=$1; [ -e runs/$t.ok ] && exit 0; a=${t%%-*}; u=${t#*-}; L=$(grep "^$t " runs.list | cut -d' ' -f2); E=""; [ "$L" != "-" ] && E="LAW=${L%%=*} VAL=${L#*=}"
  env SEED=1 LAWMUT=0 TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 F=/home/user/h704-snap/A-L20-$u.json INDEX=../../../engine.html TICKS=4000 EVERY=100 $E timeout 1700 node replay2.js > runs/$t.jsonl 2> runs/$t.err && touch runs/$t.ok; }
export -f one; printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
