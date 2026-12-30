#!/usr/bin/env python3
# #757 (design): KINDS WITH A PLACE.  python3 near.py in.html out.html
# A newborn's kind was the best of three creatures drawn from the whole universe. TASK_ASKKN=n: each of the three is the nearest to the birthplace of n drawn at random (by distance squared, so it needs no scale); 0 or 1 as before, the same draws.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("let askKdOf=-1; function askPickKin(m){","const ASK_KN=__tk('__TASK_ASKKN',0)|0; let askAtP=-1; function askNearOf(m){ let i=rAll[(aR()*m)|0]; if(ASK_KN<2||askAtP<0)return i; const x=px[askAtP], y=py[askAtP]; let d=palive[i]?(px[i]-x)**2+(py[i]-y)**2:Infinity; for(let q=1;q<ASK_KN;q++){ const j=rAll[(aR()*m)|0]; if(!palive[j]||j===askAtP)continue; const e=(px[j]-x)**2+(py[j]-y)**2; if(e<d){ d=e; i=j; } } return i; }\nlet askKdOf=-1; function askPickKin(m){")
r("for(let q=0;q<ASK_KT;q++){ const i=rAll[(aR()*m)|0]; if(!palive[i])continue; const v=ASK_KT>1","for(let q=0;q<ASK_KT;q++){ const i=askNearOf(m); if(!palive[i])continue; const v=ASK_KT>1")
r("askDon=askPick(m0); }","askAtP=i; askDon=askPick(m0); askAtP=-1; }")
open(sys.argv[2],'w').write(s)
