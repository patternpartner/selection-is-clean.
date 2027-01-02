# #850 line 1 (running tally): per universe, the union of kindsNew keys over all readings so far, gained per 10,000 of that
# universe's OWN ticks (snapshot ticks at each kept save, from fpcheck.txt), interval by interval. Thirds are ruled at the end. python3 union.py
import json,re,os
S={}
for l in open('lab/port/out-850/fpcheck.txt'):
    m=re.match(r'== leg (\d+) ',l)
    if m: S[int(m[1])]={u:int(t) for u,t in re.findall(r'(collective|u0|u1)\s+snap ticks\s+(\d+)',l)}
for u in ('collective','u0','u1'):
    U=set(); prev=None; out=[]
    for L in range(4,200,4):
        f='/home/user/n850/keys/L%d-%s.keys.json'%(L,u)
        if not os.path.exists(f): break
        k=set(json.load(open(f))['kindsNew']); before=len(U); U|=k
        if prev is not None: out.append('L%d-%d +%d per 10k ticks %.0f (ticks %d)'%(prev,L,len(U)-before,(len(U)-before)/(S[L][u]-S[prev][u])*1e4,S[L][u]-S[prev][u]))
        prev=L
    print(u,'union',len(U),'|',' ; '.join(out))
