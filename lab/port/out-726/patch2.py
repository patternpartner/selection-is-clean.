# #726: the save holds a mastered ask once. World untouched. python3 patch2.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("b:Array.from(cut(askBorn,1)),lk:askLook,pw:ASK_RG>1?askPW.map(pack):pack(askPW[0]),pl:ASK_RG>1?askPL.map(x=>x.slice()):askPL[0].slice(),",
  "b:Array.from(cut(askBorn,1),(v,q)=>askMast[((q/om)|0)*ASK_M+q%om]>0?0:v),lk:askLook,...once,")
r("const o={v:ASK_RG>1?2:1,s:askS,","""const once=(()=>{ const pi=[], W=[], L=[]; for(let g=0;g<ASK_RG;g++){ const a=[], w=[], l=[]; askPW[g].forEach((x,q)=>{ const k=askAt[g].get(aKey(x,0)); if(k!==undefined&&askMast[g*ASK_M+k]>0&&askL[g*ASK_M+k]===askPL[g][q])a.push(k); else { a.push(-1); w.push(x); l.push(askPL[g][q]); } }); pi.push(a); W.push(pack(w)); L.push(l); } return {pi,pw:ASK_RG>1?W:W[0],pl:ASK_RG>1?L:L[0]}; })();   /* #726: what was mastered and is still on the list is named by its place (pi), not written a second time */ const o={v:ASK_RG>1?2:1,s:askS,""")
r("for(let q=0;q*8<P.length;q++){ const x=P.slice(q*8,q*8+8); askPW[g].push(x); askPL[g].push(pl[q]|0); { const y=aKey(x,0); kn.add(y); askLv[g].set(y,pl[q]|0); } }",
  "const pi=!deal&&Array.isArray(A.pi)?A.pi[g]:null, np=pi?pi.length:P.length>>3; for(let q=0,z=0;q<np;q++){ const k=pi?pi[q]:-1, K=(g*ASK_M+k)*8, x=k<0?P.slice(z*8,z*8+8):askW.slice(K,K+8), v=(k<0?pl[z++]:askL[g*ASK_M+k])|0; askPW[g].push(x); askPL[g].push(v); { const y=aKey(x,0); kn.add(y); askLv[g].set(y,v); } }")
open(sys.argv[2],'w').write(s)
