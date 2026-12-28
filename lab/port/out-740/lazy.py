#!/usr/bin/env python3
# #740: a save's circuits are opened one at a time. python3 lazy.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# the patch, straight into an array of the right length
r("""function askPatch(t,r){ const a=[]; let j=0; for(const k of t.slice(1).match(/[CSH][0-9a-z]+/g)||[]){ const x=k.slice(1); if(k[0]==='H'){ for(let q=0;q<x.length;q+=4)a.push(parseInt(x.slice(q,q+4),16)); } else { const n=parseInt(x,36); if(!(n>0)||j+n>r.length)throw new Error('ask table'); if(k[0]==='C')for(let q=0;q<n;q++)a.push(r[j+q]); j+=n; } } return Uint16Array.from(a); }""",
"""function askPatch(t,r){ const K=t.slice(1).match(/[CSH][0-9a-z]+/g)||[]; let l=0, j=0, w=0; for(const k of K)l+=k[0]==='H'?Math.ceil((k.length-1)/4):k[0]==='C'?parseInt(k.slice(1),36):0; if(!(l<=16777216))throw new Error('ask table'); const a=new Uint16Array(l); for(const k of K){ const x=k.slice(1); if(k[0]==='H'){ for(let q=0;q<x.length;q+=4)a[w++]=parseInt(x.slice(q,q+4),16); } else { const n=parseInt(x,36); if(!(n>0)||j+n>r.length)throw new Error('ask table'); if(k[0]==='C'){ a.set(r.subarray(j,j+n),w); w+=n; } j+=n; } } return a; }""")
r("function askOpen(A){ if(A.d===undefined){ const d=[]; let r=null;","""/* #740: ONE CIRCUIT OPEN AT A TIME. A grown universe has 1,500 circuits of a quarter of a million instructions, and a reload unpacked them all, side by side, before any was folded into shared blocks: a gigabyte for seconds. A save of today's kind (v 4) hands out empty circuits first (askLazy), and askLoad fills and folds them in the order of the
   table, each from the one before it. Whatever is left unfilled, because the lists would not load, is unpacked as before (askSettle) */
const askLazy=A=>A.v===4&&A.hx===2&&(A.rn||4)-1>=ARM&&A.t.length>0&&A.t.every(t=>typeof t==='string');
function askFold(A){ let r=null; for(let q=0;q<A.t.length;q++){ const t=A.t[q], p=A.d[q]; r=t[0]==='='?askPatch(t,r):askUnhex(t); if(p.b!==undefined||p.raw!==null)continue; p.raw=r; p.length=r.length; askChunk(p); } }
function askSettle(A){ if(!A||!Array.isArray(A.d)||!A.d.some(p=>p!==null&&p.b===undefined&&p.raw===null))return; try{ let r=null; for(let q=0;q<A.t.length;q++){ const t=A.t[q], p=A.d[q]; r=t[0]==='='?askPatch(t,r):askUnhex(t); if(p.b===undefined&&p.raw===null){ p.raw=r; p.length=r.length; } } }catch(_){ for(let i=0;i<N;i++) if(aProg[i]!==null&&aProg[i].b===undefined&&aProg[i].raw===null){ aProg[i]=null; aGen[i]=0; } } }
function askOpen(A){ if(A.d===undefined&&askLazy(A))A.d=A.t.map(()=>{ const p=askMk([]); p.raw=null; return p; }); if(A.d===undefined){ const d=[]; let r=null;""")
r("if(A.v===4){ const RK=askRank(askOpen(A)),","if(A.v===4){ if(askLazy(A)){ askOpen(A); askFold(A); } const RK=askRank(askOpen(A)),")
r("function askLoad(A){ if(!A||","function askLoad(A){ askLoad0(A); askSettle(A); } function askLoad0(A){ if(!A||")
# the creatures' rows: only the part in use is wiped, so that the rest is never touched
r("askOn.fill(0); askMast.fill(0); aCan.fill(0); askHi=0;","askOn.fill(0); askMast.fill(0); if(askHi>0)for(let i=0;i<CAP;i++)aCan.fill(0,i*ASK_FW,i*ASK_FW+askHi); askHi=0;")
open(sys.argv[2],'w').write(s)
