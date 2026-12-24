import json,sys,os
D=sys.argv[1] if len(sys.argv)>1 else 'lab/port/out-702'
for L in range(1,21):
    o=[]
    for a in 'AB':
        f=f'{D}/{a}-leg{L}.jsonl'
        if not os.path.exists(f) or not os.path.exists(f'{D}/leg{L}.done'): break
        R=[json.loads(l) for l in open(f) if l.startswith('{')]; r=[x for x in R if x.get('slots')][-1]; ks=[x['K'] for x in R if 'K' in x]
        s={k:sum((q[12].get(k) or 0) for q in r['slots']) for k in ('runs','steps','outs','trivial','refused','dirty','paid','zN','zQ','z8','full','est','income')}
        o.append([ks[-1]-ks[1],s['runs']/1e6,s['steps']/s['runs'],s['outs']/s['steps'],s['trivial']/s['outs'],s['refused']/s['outs'],s['paid']/s['outs'],s['zN']/s['paid'],s['zQ']/s['zN'],s['z8']/s['zN'],s['income']/s['paid'],s['est']])
    if len(o)==2:
        N=['ticks','runs','steps/run','outs/step','trivial','refused','paid/out','new/paid','deep/new','z8/new','pay','est']
        print('leg',L,'  '.join('%s %.4g>%.4g'%(n,x,y) for n,x,y in zip(N,*o)))
