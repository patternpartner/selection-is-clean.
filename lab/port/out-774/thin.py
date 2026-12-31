#!/usr/bin/env python3
# #775: REGISTERS WRITTEN DOWN FOR NOTHING.   python3 thin.py in.html out.html
# Every block a copy makes wrote its registers down (8 KB a word at sixteen inputs) and all of them stood until the next look, some 1,300 copies. Now a copy writes down those of its last blocks and of every 64th only, as a look would leave it;
# and the index of tables already written down (askNm) is two generations of TASK_ASKNMB megabytes. TASK_ASKNMB=0: one generation. A cache only: the world and its saves are the same.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("const askNo={h:0,g:0,w:null};","const ASK_NMB=Math.max(0,__tk('__TASK_ASKNMB',24))*1e6; let askNew=0, askNmO=null;   /* #775: the index of register tables written down is two generations (askNm, askNmO) of so many bytes each, and askChain keeps only the registers a look would keep: what 1,300 copies had written down stood until the next look, half of a grown universe's arrays. A cache: the world does not see it */\nconst askNo={h:0,g:0,w:null};")
r("n=askNm.get(k); if(n===undefined){","n=askNm.get(k); if(n===undefined&&askNmO!==null){ n=askNmO.get(k); if(n!==undefined)askNm.set(k,n); } if(n===undefined){")
r("w:aReg.slice(o,o+askLeast(aReg,o,W))}; askNm.set(k,n);","w:aReg.slice(o,o+askLeast(aReg,o,W))}; askNew+=n.w.length*4; if(ASK_NMB>0&&askNew>ASK_NMB){ askNew=0; askNmO=askNm; askNm=new Map(); } askNm.set(k,n);")
r("askNm=new Map(); const nm=S=>","askNew=0; askNmO=null; askNm=new Map(); const nm=S=>")
i=s.index("let askF=0; function askChain(T,B,lo){"); j=s.index("return B.pre(f0,out); }",i)
s=s[:i]+"""let askF=0; function askChain(T,B,lo){ const n=lo+T.length; let f=lo; while(f<n&&f<B.length&&T[f-lo]===B.at(f))f++; const f0=askF=f, out=[], M=askEvery(); let i=f>0?B.at(f-1).j:askS0, live=false, c=0, tl=n; while(tl>f&&c<ASK_TAIL){ tl--; c+=(T[tl-lo].o||T[tl-lo]).length; }
  /* #775: the registers stand in aReg from one new block to the next (live); they are written down only for the last blocks and at every 64th, which is what a look keeps */
  const put=(o,k)=>{ if(!live){ let e=k===f0&&k<B.length?B.at(k).e:null; if(e===null||e===undefined){ if(out.length===0)e=askAtB(B,f0); else { const A=B.pre(f0,out); e=askAtB(A,A.length); } } askPutR(e); live=true; } const z=askBlock(o,k>=tl||((f0+out.length)&M)===0?askSnap():null,i,true,true); out.push(z); i=z.j; };
  for(;f<n;f++){ const z=T[f-lo]; if(z.o!==undefined&&z.i===i){ out.push(z); i=z.j; live=false; continue; } const o=z.o!==undefined?z.o:z; if(o.length===0)continue; if(o.length<=ASK_BL)put(o,f); else { const m=f===n-1?o.length-48:o.length>>1; put(o.slice(0,m),f); put(o.slice(m),f); } }
  """+s[j:]
r("Math.min(ASK_POOL*(ASK_TAIL+ASK_REG),askPz+1024);","Math.min(ASK_POOL*(ASK_TAIL+ASK_REG),askPz+Math.max(1024,askPz>>2));")
open(sys.argv[2],'w').write(s)
