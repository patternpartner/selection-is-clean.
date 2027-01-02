import json,os
for u in ('u0','u1','collective'):
    for L in (8,24,44,68):
        f=f'/home/user/h797/saves/L{L}-{u}.json'; d=json.load(open(f)); P=json.loads(d['p']); w=P['world']; w=json.loads(w) if isinstance(w,str) else w; a=w['ask']
        r={k:len(v) if isinstance(v,(str,list)) else len(json.dumps(v)) for k,v in a.items() if isinstance(v,(str,list,dict))}; top=sorted(r.items(),key=lambda x:-(x[1] if isinstance(a[x[0]],str) else len(json.dumps(a[x[0]]))))
        sz={k:len(v) if isinstance(v,str) else len(json.dumps(v)) for k,v in a.items()}
        other={k:len(json.dumps(v)) for k,v in w.items() if k!='ask'}
        print(u,L,'MB %.0f'%(os.path.getsize(f)/1e6),'ever',a['n'],'places',sum(a['on']),'circuits',len(a['t']),'| ask parts MB',{k:round(v/1e6,2) for k,v in sorted(sz.items(),key=lambda x:-x[1])[:6]},'| other',{k:round(v/1e6,2) for k,v in sorted(other.items(),key=lambda x:-x[1])[:4]},flush=True)
