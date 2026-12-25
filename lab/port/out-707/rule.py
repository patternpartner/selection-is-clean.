# #707's lines from the field data.   python3 lab/port/out-707/rule.py
import json,re,os
O='lab/port/out-707'; m=lambda v:sum(v)/len(v); R={'A':0,'B':0}; N={'A':[0,0,0],'B':[0,0,0]}
for L in range(1,21):
    if not os.path.exists(f'{O}/leg{L}.done'): continue
    H={'A':[],'B':[]}; S={'A':[],'B':[]}; W={'A':[],'B':[]}
    for l in open(f'{O}/asks-leg{L}.txt'):
        if l[1:3]!='-L': continue
        H[l[0]].append(float(re.search(r'asks held ([\d.]+)',l).group(1))); S[l[0]].append(float(re.search(r'level sum ([\d.]+)',l).group(1))); W[l[0]].append(int(re.search(r'works (\d+)',l).group(1)))
    r={}
    for a in 'AB':
        X=[json.loads(l) for l in open(f'{O}/{a}-leg{L}.jsonl') if l.startswith('{')]; x=[q for q in X if q.get('slots')][-1]
        g=lambda k:sum((q[12].get(k) or 0) for q in x['slots']); r[a]=g('runs'); R[a]+=r[a]; N[a]=[p+g(k) for p,k in zip(N[a],('zN','zQ','z8'))]
    print(f'leg {L}  held A',*H['A'],' B',*H['B'],' B/A %.3f'%(m(H['B'])/m(H['A'])),'over in',sum(b>a for a,b in zip(H['A'],H['B'])),'of 3 | levels B/A %.3f'%(m(S['B'])/m(S['A'])),'| best works',W['A'],W['B'],'| creature-ticks B/A %.3f, so far %.3f'%(r['B']/r['A'],R['B']/R['A']),'| so far new, deep, deepest',*['%.3f'%(b/a) for a,b in zip(N['A'],N['B'])])
