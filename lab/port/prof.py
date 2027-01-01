# the functions a .cpuprofile's ticks went to, and with LINES=fn the lines of one function.  python3 -I prof.py DIR [fn]
import json,glob,sys
p=json.load(open(sorted(glob.glob(sys.argv[1]+'/*.cpuprofile'))[-1])); N={n['id']:n for n in p['nodes']}; par={}
for n in p['nodes']:
    for c in n.get('children',[]): par[c]=n['id']
memo={}
def under(i):
    j=i
    while True:
        if N[j]['callFrame']['functionName'] in('loop','loopG'): return True
        if j not in par: return False
        j=par[j]
self={}; tot=0
for s,d in zip(p['samples'],p['timeDeltas']):
    f=N[s]['callFrame']; u=memo.get(s)
    if u is None: u=memo[s]=under(s)
    if not u and f['functionName']!='(garbage collector)': continue
    tot+=d; k=f['functionName']+':'+str(f['lineNumber']+1); self[k]=self.get(k,0)+d
print(round(tot/1e6,1),'s'); print('  '.join(f'{k} {v/tot*100:.1f}' for k,v in sorted(self.items(),key=lambda x:-x[1])[:40]))
for fn in sys.argv[2:]:
    L={}; t=0
    for n in p['nodes']:
        if n['callFrame']['functionName']==fn:
            for x in n.get('positionTicks',[]): L[x['line']]=L.get(x['line'],0)+x['ticks']; t+=x['ticks']
    print(fn,' '.join(f'{l}:{v/max(1,t)*100:.0f}%' for l,v in sorted(L.items(),key=lambda x:-x[1])[:12]))
