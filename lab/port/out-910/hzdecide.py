# the lines of HORIZON.md
import json
O='lab/port/out-910/'; Z='/home/user/hz910/'; U=('u0','u1','collective'); R={}
for a in 'AB':
    r={'at':{},'new':{},'big':[],'zQ':0,'mem':0,'ok':True,'ticks':0,'grade':[0,0]}; low={}
    for u in U:
        seen=set()
        for L in (2,4,6,8,10):
            d=json.load(open(f'{Z}{a}/keys-{L}-{u}.json')); V=dict(zip(d['kindsNew'],d['newV'])); w=set(V)-seen; seen|=w
            k=json.loads(open(f'{O}r/hz{a}{L}-{u}.json').read().strip().split('\n')[-1])['kinds']; r['at'][f'{L}-{u}']=k; r['new'][f'{L}-{u}']=len(w)
            if L>=6: r['grade'][0]+=sum(V[x] for x in w); r['grade'][1]+=len(w); c=json.loads(json.loads(open(f'{Z}{a}/saves/L{L}-{u}.json').read())['p'])['world']['ask']['kh']['s'][-1]; r['big'].append(max(c[1::2])/sum(c[1::2]))
    for L in range(1,11):
        J=[json.loads(x) for x in open(f'{O}hz{a}-leg{L}.jsonl') if x.startswith('{')]; K=[j['K'] for j in J if 'K' in j]; s=[j for j in J if j.get('slots')][-1]['slots']
        r['ok']&=len(s)==3 and not any(j.get('threw') for j in J)
        for x in s:
            if L>1: r['ok']&=(x[6] or 0)>0
            low.setdefault(x[0],[]).append(x[2]<1000)
            if L>=6: r['zQ']+=x[12].get('zQ') or 0
        if L>=6: r['ticks']+=K[-1]-K[0]
    r['ok']&=not any(v[i] and v[i+1] for v in low.values() for i in range(9))
    for l in open(O+'hz-legs.txt'):
        w=l.split()
        if w[0]==a and int(w[2]) in (8,9,10): r['mem']=max(r['mem'],int(w[w.index('after2min')+1]))
    r['big']=sum(r['big'])/len(r['big']); R[a]=r; print(a,r)
A,B=R['A'],R['B']; s=lambda r,k:sum(v for x,v in r[k].items() if int(x.split('-')[0])>=6); rat=lambda k:' '.join('%s:%.2f'%(x,B[k][x]/A[k][x]) for x in A[k])
print('1 at one time %.3f (0.95)'%(s(B,'at')/s(A,'at')),rat('at')); print('2 never seen %.3f (0.90)'%(s(B,'new')/s(A,'new')),rat('new')); print('3 largest kind %.3f (1.00 or less) %.3f %.3f'%(B['big']/A['big'],A['big'],B['big']))
print('4 zQ %.3f (0.90)'%(B['zQ']/A['zQ'])); print('5 page %.3f (1.10) %d %d'%(B['mem']/A['mem'],A['mem'],B['mem'])); print('6 whole A %s B %s'%(A['ok'],B['ok'])); print('  beside: ticks %.3f, grade %.3f'%(B['ticks']/A['ticks'],B['grade'][0]/B['grade'][1]/(A['grade'][0]/A['grade'][1])))
