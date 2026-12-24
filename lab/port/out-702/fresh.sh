#!/bin/bash
# fresh.sh LABEL...   LABEL = arm-of-save_slot_engine, e.g. B_u0_A: universe u0 of arm B's leg-6 save, run on under arm A's engine (own skills not offered to INPUT).  Two at a time by default (J=).
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-702/fresh; mkdir -p $O; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=${TICKS:-5000} O L=${L:-6} SNAP=${SNAP:-/home/user/f702-snap}
one(){ IFS=_ read a s e <<< "$1"; [ -s $O/$1.txt ] && grep -q '"t"' $O/$1.txt && [ -e $O/$1.done ] && exit 0; SAVE=$SNAP/$a-L$L-$s.json INDEX=lab/port/out-702/x-$e.html timeout 1650 node --max-old-space-size=3500 lab/port/out-702/fresh.js > $O/$1.txt 2>&1 && touch $O/$1.done; }; export -f one
printf '%s\n' "$@" | xargs -P ${J:-3} -I{} bash -c 'one {}'
