#!/bin/bash
# #599 part 2 (#696 on #590's night): X = first save (n02, ~44 min), Y = last (n20, ~440 min) of universe u, in ANOTHER universe's last-save world (HOMEF), 264 equal steps, seeds 1 2. Skips finished.
S=/home/user/p591; O=lab/port/out-599; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=251
{ for u in collective u0 u1; do for h in collective u0 u1; do [ $h = $u ] && continue; for s in 1 2; do echo "264-$u-in_$h-$s X=$S/n02-$u.json Y=$S/n20-$u.json HOMEF=$S/n20-$h.json SEED=$s"; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || INDEX=$PWD/lab/port/out-686/x-264.html env "$@" timeout 900 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
touch $O/set.done
