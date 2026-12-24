#!/bin/bash
# more.sh DIR : 300 strangers together/scattered; then later creatures rare in the earlier world of their own universe
D=$1; O=lab/port/out-685; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20; F=f683A-L6
{ for u in u0 collective u1; do for n in 17 100; do for s in 1 2; do echo "t$n-later-into-$u-$s X=$D/f683A-L3-$u.json Y=$D/f683A-L6-$u.json SEED=$s RARE=$n"; done; done; done
  for p in "collective u0" "u0 u1" "u1 collective"; do set -- $p; for s in 1 2; do for c in "" 1; do echo "${c:+c}s300-$2-into-$1-$s X=$D/$F-$1.json Y=$D/$F-$2.json SEED=$s RARE=300 CLUSTER=$c"; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" HOME=X TICKS=251 timeout 900 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
