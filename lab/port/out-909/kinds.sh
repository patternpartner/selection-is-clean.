#!/bin/bash
# #909: kinds of skill from the saves, resumable. Only after run 4's second leg (PREREG.md).   bash lab/port/out-909/kinds.sh [CORES=2,3]
cd /home/user/selection-is-clean. || exit 1; [ -e lab/port/out-909/r4-leg2.done ] || { echo "not yet: run 4 has not ended"; exit 1; }
export O=lab/port/out-909 H=/home/user/h909 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2
rd(){ W=$H/run$1; f=$W/keys-$2-$3.json; [ -s $f ] && exit 0; mkdir -p $O/r; TASK_ASKKEEP=0 KEYS=$f LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=4000 lab/port/ask-sim.js $O/xA.html $W/saves/L$2-$3.json 2>$W/err-$2-$3 | grep '^{' > $O/r/run$1-$2-$3.json; [ -s $f ] || echo "FAIL $1 $2 $3"; }; export -f rd
for N in 1 2 3 4; do for L in 1 2; do for u in u0 u1 collective; do echo $N $L $u; done; done; done | taskset -c ${1:-2,3} xargs -P2 -L1 bash -c 'rd $0 $1 $2'; python3 lab/port/out-909/decide.py
