#!/bin/bash
# #838 (measuring session): the one reading after leg 12. ask-kinds.js (engine branch at the read) in B's engine on the leg-5 and leg-12 saves; the leg-5 reads stand in for the start, so decide.py's gains are leg 12 minus leg 5.  Finished parts are kept.
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n737; O=lab/port/out-734/N16/h12; mkdir -p $O; export TASKS=1 TASK_N0=8 TASK_NMAX=8 H O
rd(){ [ -s $O/r-$1.json ] || { TASK_ASKNMAX=$([ ${1:0:1} = B ] && echo 16 || echo 12) LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/claude-0/s/960616844022/scratchpad/k$1- PATCH=lab/port/ask-kinds.js REF=$H/S-L0- node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-734/xB.html $H/$1.json 2>/dev/null | grep '^{' | tail -1 > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; rm -f /tmp/claude-0/s/960616844022/scratchpad/k$1-*; }; }; export -f rd
ls $H/[AB]-L5-*.json $H/[AB]-L12-*.json | xargs -n1 basename -s .json | xargs -P3 -I{} bash -c 'rd {}'
[ $(ls $O/r-*.json | wc -l) = 12 ] || { echo "reads missing"; exit 1; }
python3 - <<'PY' > $O/decide838.txt
# decide.py takes ONE start for both arms; #838's start is each arm's OWN leg 5, so the lines are computed here, with decide.py's thresholds and fields
import json,os
O=os.environ['O']; U=('collective','u0','u1'); R={}
for a in 'AB':
  for L in (5,12):
    for u in U: R[a,L,u]=json.load(open('%s/r-%s-L%d-%s.json'%(O,a,L,u)))
g=lambda a,k,u: R[a,12,u][k]-R[a,5,u][k]
ok=[]
def line(n,k,need):
  b=sum(g('B',k,u) for u in U); a=sum(g('A',k,u) for u in U); r=b/a if a>0 else float('inf')
  ok.append(r>=need); print('HOLDS' if ok[-1] else 'FAILS',n,k,'gained legs 6-12 B/A %.3f (needs %.2f)'%(r,need),'| per universe',' '.join('%.2f'%(g('B',k,u)/g('A',k,u)) if g('A',k,u) else 'inf' for u in U),'| B',[round(g('B',k,u)) for u in U],'A',[round(g('A',k,u)) for u in U])
line('1','kindsNew',1.2); line('1b','strict',1.1); line('2','sum',1.1); line('3','common',.9); line('3','held',.9)
s=sum(R['B',12,u]['start'] for u in U)/sum(R['A',12,u]['start'] for u in U); ok.append(s>=.97); print('HOLDS' if ok[-1] else 'FAILS','4 starting lists at leg 12 B/A %.3f (needs 0.97)'%s)
al=[(R['A',12,u]['alive'],R['B',12,u]['alive']) for u in U]; ok.append(all(b>=1000 or a<1000 for a,b in al)); print('HOLDS' if ok[-1] else 'FAILS','6 alive (A,B)',al)
print('STAYS' if all(ok) else 'FAILS: the sixteen inputs do not ship')
print('reported:')
for k in ('new12','raw','core','kinds'):
  b=sum(g('B',k,u) for u in U); a=sum(g('A',k,u) for u in U); print('  ',k,'gained B/A %.3f'%(b/a if a else float('inf')),'B',[round(g('B',k,u)) for u in U],'A',[round(g('A',k,u)) for u in U])
for u in U:
  b=R['B',12,u]; print('  ',u,'B meanBy 5-16',b.get('meanBy'),'| newBy',b.get('newBy'),'| ni',b['ni'],'needs',b['needs'],'| variety',b.get('variety'))
  nb=b.get('newBy')
  if nb:
    v=[float(x) for x in str(nb).split()]; print('     share of kindsNew needing all 16: %.3f'%(v[-1]/sum(v)) if sum(v) else '')
PY
[ -s $O/size.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L12-*.json > $O/size.txt
if [ ! -s $O/cost.txt ]; then for u in collective u0 u1; do for a in A B; do (F=$H/$a-L12-$u.json INDEX=lab/port/out-734/x$a.html TICKS=250 node lab/port/ask-cost.js > $O/c-$a-$u.txt) & done; wait; done; for a in A B; do for u in collective u0 u1; do echo "$a $(cat $O/c-$a-$u.txt)"; done; done > $O/cost.txt; rm -f $O/c-?-*.txt; fi
echo read838 done
