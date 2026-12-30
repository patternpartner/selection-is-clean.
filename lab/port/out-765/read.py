# #765: lines 1-5.  python3 lab/port/out-765/read.py      (written while A ran)
import json,os
O='lab/port/out-765/'; R={}
for a,L in (('A',1),('B',1),('C',1),('C',2),('C',3)):
    p=O+'%s-leg%d.jsonl'%(a,L)
    if not os.path.exists(p): continue
    J=[json.loads(l) for l in open(p) if l.startswith('{')]; J=[j for j in J if 'slots' in j]; m=[l.split() for l in open(O+'%s-mem%d.txt'%(a,L)) if len(l.split())>=4]
    e=J[-1]; f=[s for s in e['slots'] if not s[0].startswith('L')]; d=[s for s in e['slots'] if s[0].startswith('L')]
    R[a+str(L)]={'peak':max(int(w[3]) for w in m),'K':e['K']-(J[0]['K'] if L>1 else 0),'deepS':sum(s[3] for s in d),'nd':len(d)}
    print(a,L,'page highest',R[a+str(L)]['peak'],'ticks',R[a+str(L)]['K'],'found underneath %.1f M in %d'%(R[a+str(L)]['deepS']/1e6,len(d)),'| underneath ticks',sum(s[1] for s in d),'| face',[(s[0],s[1],s[2],round(s[3]/1e6,1)) for s in f],'| alive',e.get('A'),'threw',[j['threw'] for j in J if j.get('threw')],'| F %.1f M'%(e['F']/1e6),'| first row U',J[0].get('U'))
for b in ('B1','C1'):
    if b in R: print(b,'line 1 %.3f (<=1.15)  line 2 %.3f (>=.85)  line 3 %.3f (>=.85)'%tuple(R[b][k]/R['A1'][k] for k in ('peak','K','deepS')))
