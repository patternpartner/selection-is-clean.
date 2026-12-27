# #733: relatives share a trunk; the same circuits bit for bit. python3 trunk.py in out   (in: engine with #731's speed.py)
import sys
s=open(sys.argv[1]).read()
def cut(a,b,x):
    global s; assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+x+s[j:]
cut("function askEval(i){","function askCopy(w,r){","""/* #731, #733: A CHILD DOES WHAT ITS PARENT'S FIRST BLOCKS DO, and relatives share those. A trunk K is the first j blocks of B, on top of an older trunk (up); what it does (w: a bit an ask of region g, s their grades, n how many, at list version v) is worked out once for all who have it, and what is new to the lists in it once a look */
function askTrunk(K,g,V){ if(K.v===V&&K.g===g)return K; let w=K.w, s=0, n=0, j=0; if(w===null||w.length!==askHi)K.w=w=new Uint32Array(askHi); if(K.up!==null){ const U=askTrunk(K.up,g,V); w.set(U.w); s=U.s; n=U.n; j=U.j; } else w.fill(0); const lb=g*ASK_M;
  for(const B=K.B;j<K.j;j++){ const z=B[j], H=z.v===V?z.h:askHits(z,g); for(let q=0, e=H.length;q<e;q++){ const k=H[q], f=k>>5, m=1<<(k&31); if((w[f]&m)===0){ w[f]|=m; s+=askGr[lb+k]; n++; } } } K.v=V; K.g=g; K.s=s; K.n=n; return K; }
function askEval(i){ const g0=aRg[i], lb=g0*ASK_M, p=aProg[i], b=i*ASK_FW; if(p===null){ aCan.fill(0,b,b+askHi); aSum[i]=0; aN[i]=0; return; } if(askDirty[g0])askTable(g0); const V=askVer[g0]; let sum=0, n=0, j=0; const B=p.b!==undefined?p.b:askChunk(p);
  if(p.u!==null){ const u=p.u, f=p.f; let d=u.k; while(d!==null&&d.j>f)d=d.up; if(f-(d===null?0:d.j)>=ASK_TR){ const K={B:B.slice(0,f-2),j:f-2,up:d,g:-1,v:0,w:null,s:0,n:0,lk:-1,nw:null}; if(u.k===d)u.k=K; d=K; } p.k=d; p.u=null; }
  if(p.k!==null){ const K=askTrunk(p.k,g0,V); aCan.set(K.w,b); sum=K.s; n=K.n; j=K.j; } else aCan.fill(0,b,b+askHi);
  for(;j<B.length;j++){ const z=B[j], H=z.v===V?z.h:askHits(z,g0); for(let q=0, e=H.length;q<e;q++){ const k=H[q], f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; sum+=askGr[lb+k]; n++; } } }
  aSum[i]=sum; aN[i]=n; } const ASK_TR=24;   /* #726: what a circuit is worth is the sum of the grades of what it does */
""")
cut("  if(askCame.length===0)return; if(askDirty[g])askTable(g);","function askGrow(){","""  if(askCame.length===0)return; if(askDirty[g])askTable(g); const V=askVer[g], lb=g*ASK_M, is=new Uint8Array(ASK_M), none=[]; for(const k of askCame)is[k]=1; const got=new Map(), of=z=>{ let w=got.get(z); if(w===undefined){ const H=z.v===V?z.h:askHits(z,g); w=none; for(let q=0;q<H.length;q++) if(is[H[q]]!==0){ if(w===none)w=[]; w.push(H[q]); } got.set(z,w); } return w; };
  const trunk=K=>{ if(K.lk===V)return K.nw; const o=K.up===null?[]:trunk(K.up).slice(); for(let j=K.up===null?0:K.up.j;j<K.j;j++)for(const k of of(K.B[j]))o.push(k); K.lk=V; return K.nw=o; }, put=(i,b,w)=>{ for(let q=0;q<w.length;q++){ const k=w[q], f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; aSum[i]+=askGr[lb+k]; aN[i]++; } } };
  for(const i of L){ const p=aProg[i]; if(p===null)continue; const b=i*ASK_FW, B=p.b!==undefined?p.b:askChunk(p); let j=0; if(p.k!==null){ put(i,b,trunk(p.k)); j=p.k.j; } for(;j<B.length;j++)put(i,b,of(B[j])); } }
""")
a="askNI=n; askOW=W; for(const p of P){"; assert s.count(a)==1; s=s.replace(a,"askNI=n; askOW=W; for(const p of P){ p.k=null;")
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# how many asks are done, and how many different ones: for show, counted every eighth look
r("const uni=ASK_RG>1?new Set():null;","const shw=(askLook&7)===1||tEv.aDone===undefined, uni=ASK_RG>1&&shw?new Set():null;")
r("for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++;","if(shw)for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++;")
r("E.aDone=D;","if(shw)E.aDone=D;")
open(sys.argv[2],'w').write(s)
