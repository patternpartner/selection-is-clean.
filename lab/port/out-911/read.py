import json,sys
tot=[0,0,0,0]
for f in sys.argv[1:]:
    L=[l for l in open(f) if l.startswith('TAG')]; a=json.loads(L[0][5:]); b=json.loads(L[-1][4:]); nm=a['names']; al0=a['s']['al']; al=b['s']['al']
    K0=a['s']['K']; K=b['s']['K']; T=b['s']['T']; idx={str(k):str(min(255,i+1)) for i,k in enumerate(nm)}; death=ren=kept=0; out=[]
    for k,o in K0.items():
        if o['n']<.05*al0: continue
        t=T.get(idx[k],0)/al
        if k in K: kept+=1; continue
        if t<.025: death+=1
        else: ren+=1
        out.append((k,round(o['n']/al0,3),'->',round(t,3)))
    split=rep=0; born=[]
    for k,o in K.items():
        if k in K0 or o['n']<.05*al: continue
        t=max(o['t'],key=lambda q:o['t'][q]); old=str(nm[int(t)-1]) if t!='0' else None
        if old in K: split+=1
        else: rep+=1
        born.append((k,round(o['n']/al,3),'from',old,round(o['t'][t]/o['n'],2)))
    print(f.split('/')[-1],'looks',b['look'],'start kinds',kept+death+ren,'kept name',kept,'deaths',death,'renamed',ren,out,'| new',split+rep,'split',split,'replaced',rep,born); tot[0]+=death; tot[1]+=ren; tot[2]+=split; tot[3]+=rep
print('POOLED names gone',tot[0]+tot[1],'of them deaths',tot[0],'= %.2f'%(tot[0]/max(1,tot[0]+tot[1])),'| new kinds',tot[2]+tot[3],'split off a living one',tot[2])
