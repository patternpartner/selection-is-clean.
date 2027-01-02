#!/bin/bash
# #850's claim, FIELD B: kinds (#776's reader, own earlier readings), lines of descent eight legs apart, cuts. Resumable; refuses before leg 68 is done.   bash lab/port/out-797/readB.sh [CORES=0-3] [JOBS=4]
cd /home/user/w797 || exit 1; export O=/home/user/selection-is-clean./lab/port/out-797 H=/home/user/h797 TASKS=1 TASK_N0=8 TASK_NMAX=8; [ -e $O/leg68.done ] || { echo "not yet: leg 68 has not ended"; exit 1; }; mkdir -p $O/r $H/keys
rd(){ W=$1; L=$2; u=$3; S=$H/saves/L$L-$u.json; E=$O/x797.html; F=$O/r/$W$L-$u.json; [ -s $F ] && exit 0; t0=$(date +%s)
 if [ $W = L ]; then KEYS=$H/keys/L$L-$u.txt TASK_ASKKEEP=0 LEGS=1 TICKS=0 RELOAD=0 OUT=$H/k$L- STRICT=0 PATCH=/home/user/selection-is-clean./lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $E $S 2>$O/r/err-$W$L-$u | grep '^{' > $F.part
 else EARLY=$H/saves/L$((L-8))-$u.json TASK_ASKKEEP=0 LEGS=1 TICKS=0 RELOAD=0 OUT=$H/g$L- PATCH=lab/port/out-769/lines2.js node --max-old-space-size=7000 lab/port/ask-sim.js $E $S 2>$O/r/err-$W$L-$u | grep '^{' > $F.part; fi
 [ -s $F.part ] && mv $F.part $F || echo "FAIL $W $L $u"; rm -f $H/k$L-1-$u.json $H/g$L-1-$u.json $O/r/err-$W$L-$u; echo "$W $L $u $(( $(date +%s)-t0 )) s"; }; export -f rd
( for L in 4 8 12 16 20 24 28 32 36 40 44 48 52 56 60 64 68; do for u in u0 u1 collective; do echo L $L $u; done; done; for L in 12 20 28 36 44 52 60 68 64 56 48 40; do for u in u0 u1 collective; do echo G $L $u; done; done ) | taskset -c ${1:-0-3} xargs -P${2:-4} -L1 bash -c 'rd $0 $1 $2'
[ $(ls $O/r/L*.json 2>/dev/null | wc -l) = 51 ] && [ $(ls $O/r/G*.json 2>/dev/null | wc -l) = 36 ] && echo ALL
