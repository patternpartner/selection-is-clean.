#!/bin/bash
# #910's horizon (HORIZON.md): kinds of skill at legs 2 4 6 8 10 of both arms, after leg 10 only. Resumable.   bash lab/port/out-910/hzread.sh [CORES] [JOBS]
cd /home/user/selection-is-clean. || exit 1; [ -e lab/port/out-910/hz-leg10.done ] || { echo "not yet: leg 10 has not ended"; exit 1; }
export O=lab/port/out-910 Z=/home/user/hz910 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2 STRICT=0; mkdir -p $O/r
rd(){ a=$1; L=$2; u=$3; f=$O/r/hz$a$L-$u.json; [ -s $f ] && exit 0; TASK_ASKKEEP=0 KEYS=$Z/$a/keys-$L-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$Z/$a/k$L- PATCH=lab/port/ask-kinds.js node --max-old-space-size=4000 lab/port/ask-sim.js $O/xA.html $Z/$a/saves/L$L-$u.json 2>/dev/null | grep '^{' > $f.part; [ -s $f.part ] && mv $f.part $f || echo "FAIL $*"; rm -f $Z/$a/k$L-1-$u.json; }; export -f rd
for L in 2 4 6 8 10; do for u in u0 u1 collective; do for a in A B; do echo $a $L $u; done; done; done | taskset -c ${1:-0-3} xargs -P${2:-4} -L1 bash -c 'rd $0 $1 $2'; python3 $O/hzdecide.py
