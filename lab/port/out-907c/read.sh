#!/bin/bash
# #907's registered reading (after leg 10): kinds from the saves of legs 2, 4, 6, 8, 10, then the lines.   bash lab/port/out-907c/read.sh   (resumable, cores 2,3)
cd /home/user/selection-is-clean. || exit 1; export DEVMEM=2 O=lab/port/out-907c H=/home/user/h907 TASKS=1 TASK_N0=8 TASK_NMAX=8; mkdir -p $H/read
rd(){ n=$1; u=$2; [ -s $H/read/keys-$n-$u.json ] && exit 0; TASK_ASKKEEP=0 KEYS=$H/read/keys-$n-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$H/read/k- PATCH=lab/port/ask-kinds.js timeout 1500 node --max-old-space-size=5000 lab/port/ask-sim.js $O/x907.html $H/saves/L$n-$u.json 2>$H/read/err-$n-$u.txt | grep '^{' > $H/read/r-$n-$u.json; }; export -f rd
for n in 2 4 6 8 10; do for u in u0 u1 collective; do echo $n $u; done; done | taskset -c 2,3 xargs -P2 -L1 bash -c 'rd $0 $1'
python3 - <<'P'
import json,os
H='/home/user/h907/'; O='lab/port/out-907c/'; J={}; Z={}; A={}
for L in range(1,11):
    r=[json.loads(l) for l in open(f'{O}leg{L}.jsonl') if l.startswith('{')]; J[L]=r; s=[j for j in r if j.get('slots')][-1]['slots']; A[L]={x[0]:x[1] for x in s}
T={}; N={}
for u in ('u0','u1','collective'):
    seen=set()
    for n in (2,4,6,8,10):
        S=set(json.load(open(f'{H}read/keys-{n}-{u}.json'))['kindsNew']); N[n,u]=len(S-seen); seen|=S; print(n,u,'kinds',len(S),'never seen',N[n,u],'lifetime ticks',A[n][u])
p=lambda a,b:sum(N[b,u] for u in ('u0','u1','collective'))/sum(A[b][u]-A[a][u] for u in ('u0','u1','collective'))
print('line 3, kinds never seen a tick: legs 8-10 %.3f over legs 4-6 %.3f = %.3f (0.8)'%(p(8,10),p(4,6),p(8,10)/p(4,6)))
P
