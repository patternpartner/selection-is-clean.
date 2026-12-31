#!/bin/bash
# One universe's tick split from a grown save under node (burst.js + --cpu-prof), for the engine session (ticks fell 9k -> 6.9k a leg at legs 23-24). bash run.sh L u TICKS
cd /home/user/selection-is-clean. || exit 1; L=$1; u=$2; T=${3:-100}; O=lab/port/out-847/prof; D=/tmp/claude-0/s/960616844022/scratchpad/prof-$L-$u; rm -rf $D; mkdir -p $D; t0=$(date +%s)
F=/home/user/n847/saves/L$L-$u.json INDEX=lab/port/out-847/x775.html TICKS=$T TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 1200 node --cpu-prof --cpu-prof-dir=$D --max-old-space-size=8000 lab/port/out-733/burst.js > $D/out.txt 2>&1
python3 - $D/*.cpuprofile > $O/L$L-$u.txt <<'P'
import json,sys,collections
p=json.load(open(sys.argv[1])); nodes={n['id']:n for n in p['nodes']}; self=collections.Counter()
dt=p['timeDeltas']; S=p['samples']
for s,d in zip(S,dt): n=nodes[s]['callFrame']; self[(n['functionName'] or '(anon)')+':'+str(n['lineNumber'])]+=d
tot=sum(self.values()); print('total ms',round(tot/1000))
for k,v in self.most_common(25): print('%5.1f%%  %s'%(100*v/tot,k))
P
echo "L$L-$u $T ticks $(( $(date +%s)-t0 )) s" >> $O/timing.txt; cat $O/L$L-$u.txt
