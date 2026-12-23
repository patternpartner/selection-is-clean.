# three arms x three seeds, three at a time, each seed's arms together
cd "$(dirname "$0")/../../.."; O=lab/port/out-676
one(){ local n=$1 eng=$2 s=$3; shift 3; [ -s $O/n-$n-$s.json ] && return; /usr/bin/env "$@" INDEX=$PWD/$eng TASKS=1 TASK_N0=8 TASK_NMAX=8 SEED=$s TICKS=2000 bash -c 'S=$(date +%s.%N); timeout 900 node lab/port/digest.js 2>/dev/null | tail -1; times | tail -1' > $O/n-$n-$s.json; }
for s in 11 12 13; do one base engine.html $s A=1 & one pub1 engine.html $s TASK_PUB=1 TASK_PUBN=0 & one pub3 $O/x-pub3.html $s TASK_PUB=3 TASK_PUBN=0 & wait; done
