#!/bin/bash
# #910: kinds of skill from the saves, at 2.5% of the living and at ten heads, resumable. Only after run 4's second leg (PREREG.md).   bash lab/port/out-910/kinds.sh [CORES=2,3] [JOBS=2]
cd /home/user/selection-is-clean. || exit 1; [ -e lab/port/out-910/r4-leg2.done ] || { echo "not yet: run 4 has not ended"; exit 1; }
export O=lab/port/out-910 H=/home/user/h910 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2; mkdir -p $O/r
rd(){ W=$H/run$1; T=$([ $4 = .025 ] && echo run || echo ten); f=$O/r/$T$1-$2-$3.json; [ -s $f ] && exit 0; K=$W/keys-$2-$3.json; [ $T = ten ] && K=$W/ten-$2-$3.json; SHARE=$4 TASK_ASKKEEP=0 KEYS=$K LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k$T$2- PATCH=lab/port/ask-kinds.js node --max-old-space-size=4000 lab/port/ask-sim.js $O/xA.html $W/saves/L$2-$3.json 2>$W/err-$2-$3 | grep '^{' > $f.part; [ -s $f.part ] && mv $f.part $f || echo "FAIL $*"; }; export -f rd
for S in .025 .006; do for N in 1 2 3 4; do for L in 1 2; do for u in u0 u1 collective; do echo $N $L $u $S; done; done; done; done | taskset -c ${1:-2,3} xargs -P${2:-2} -L1 bash -c 'rd $0 $1 $2 $3'; python3 lab/port/out-910/decide.py
