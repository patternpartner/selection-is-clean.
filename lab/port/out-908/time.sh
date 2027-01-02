#!/bin/bash
# a tick's cost, old against new engine, from one save, both at once and the cores swapped.  bash time.sh SAVE DEVMEM [ROUNDS] [OLD] [NEW]
cd "$(dirname "$0")/../../.."; export TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=$2 F=$1 K=0 TICKS=${T:-300}; A=${4:-engine.html}; B=${5:-lab/port/out-908/x.html}
t(){ INDEX=$1 taskset -c $2 node --max-old-space-size=5000 lab/port/age-test.js 2>/dev/null | tail -n 1 | python3 -c "import json,sys; r=json.loads(sys.stdin.read()); print('$3 core $2 ms',r['ms'],'alive',r['alive'],'mastered',r['mastered'],'seen',r['seen'])"; }
for r in $(seq ${3:-2}); do t $A 2 old & t $B 3 new & wait; t $A 3 old & t $B 2 new & wait; done
