# #718: the circuits of a save written as hex and in sorted order, so gzip sees that relatives are alike.  python3 patch.py in.html out.html
import sys,re
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("function askRow(i){"); j=s.index("function askSave(){"); assert s[j-1]=="\n"
s=s[:i]+"""function askHex(p){ let s=''; for(let q=0;q<p.length;q++)s+=(p[q]+65536).toString(16).slice(1); return s; }
function askUnhex(s){ const a=new Uint16Array(s.length>>2); for(let q=0;q<a.length;q++)a[q]=parseInt(s.slice(q*4,q*4+4),16); return a; }
function askRow(i){ if(askTab===null){ /* #718: relatives side by side and each circuit once, or gzip never sees that they are alike */ const m=new Map(), at=new Map(), t=[]; for(let q=0;q<N;q++) if(palive[q]){ const p=aProg[q]||ASK_F0; if(!m.has(p))m.set(p,askHex(p)); }
    for(const h of new Set([...m.values()].sort())){ at.set(h,t.length); t.push(h); } for(const [p,h] of m)m.set(p,at.get(h)); askTab={m,t}; }
  const p=aProg[i]||ASK_F0; let k=askTab.m.get(p); if(k===undefined){ k=askTab.t.length; askTab.t.push(askHex(p)); askTab.m.set(p,k); } return k; }
"""+s[j:]
r("askPL[0].slice(),t};","askPL[0].slice(),t,hx:1};")
r("aProg[i]=askU(P.world.ask.t[R[18]],Uint16Array);","aProg[i]=P.world.ask.hx===1?askUnhex(P.world.ask.t[R[18]]):askU(P.world.ask.t[R[18]],Uint16Array);")
open(sys.argv[2],'w').write(s)
