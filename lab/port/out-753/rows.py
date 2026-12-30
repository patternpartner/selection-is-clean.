#!/usr/bin/env python3
# #754: WHO DOES WHAT, KEPT AS DIFFERENCES.  python3 rows.py engine.html out.html
# aCan held a bit a creature an ask: 167 MB of the 341 a universe of 715,000 instructions holds in arrays, and it grew with the list. Relatives do nearly the same things, so a creature's row is now a
# reference R that relatives share (a bit an ask) and a short list D of the places where the creature differs from it. The same rows exactly, and so the same world and the same saves.
import sys,re
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
i=s.index("let ASK_FW=Math.min(ASK_M>>5"); j=s.index("\n",i); assert "function askRoom(f)" in s[i:j]
s=s[:i]+r'''/* #754: WHO DOES WHAT, AS DIFFERENCES. aRr[i] is a reference shared by relatives (w: a bit an ask of region g), aRd[i] the places where creature i is not as it says; neither list nor row is changed in place, so a copy shares both. A reference is put right at every look in which somebody living uses it (lk), and one that was not is never taken up again.
   askRm: a bit an ask, all zero between uses */
const askE0={w:new Uint32Array(0),g:-1,c:0,t:0,n:0,gz:0,nl:null,lk:-1}, askD0=new Int32Array(0), aRr=new Array(ASK_ON?CAP:0).fill(askE0), aRd=new Array(ASK_ON?CAP:0).fill(askD0), askRm=new Uint32Array(ASK_ON?ASK_M>>5:0); let askRt=0, askUt=new Int32Array(ASK_ON?4096:0), askDt=new Int32Array(ASK_ON?4096:0), askRb=new Uint32Array(0);
const askGoneN=[];   /* places given up that nobody living filled */
const askGrowI=(a,n)=>{ const b=new Int32Array(Math.max(n,a.length*2)); b.set(a); return b; }, askLmt=()=>Math.max(256,askHi>>5);
function askRowsOff(){ aRr.fill(askE0); aRd.fill(askD0); askRs=[]; }
function askRowOf(i){ const n=askHi; if(askRb.length<n)askRb=new Uint32Array(n+1024); const a=askRb, R=aRr[i].w; a.fill(0,0,n); a.set(R.length>n?R.subarray(0,n):R); for(const k of aRd[i])a[k>>5]^=1<<(k&31); return a; }   /* creature i's row, written out (until the next call) */
let askRs=[];   /* the last references made */
function askRdf(K,R,V){ const lim=askLmt(); if(K!==null&&K.dc!==undefined&&K.dv===V)for(const e of K.dc) if(e.R===R&&e.c===R.c&&e.lim===lim)return e.d; const A=K===null?askRm:K.w, B=R.w, m=askHi; let n=0, d=null; if(askDt.length<lim+64)askDt=askGrowI(askDt,lim+64); for(let f=0;f<m&&n<=lim;f++){ let v=(A[f]^(f<B.length?B[f]:0))|0; while(v!==0){ const t=v&-v; askDt[n++]=f*32+31-Math.clz32(t); v^=t; } }
  if(n<=lim){ for(let f=m;f<B.length;f++) if(B[f]!==0){ n=lim+1; break; } } if(n<=lim)d=askDt.slice(0,n); if(K===null)return d; if(K.dc===undefined||K.dv!==V){ K.dc=[]; K.dv=V; } if(K.dc.length>=24)K.dc.shift(); K.dc.push({R,c:R.c,lim,d}); return d; }   /* where trunk K (none: the row marked in askRm) and reference R differ, or null when that is too many places */
function askRowSet(i,K,n,g,V,ref){ const u=askUt, M=askRm, lim=askLmt(); let R=ref, d=null; for(let a=0, e=3+askRs.length;a<e&&d===null;a++){ R=a===0?ref:a===1?aRr[i]:a===2?(K!==null?K.R:undefined):askRs[e-1-a]; if(R===undefined||R===null||R.g!==g||R.lk!==askLook)continue; d=askRdf(K,R,V); }
  if(d!==null&&K===null){ for(let q=0;q<n;q++)M[u[q]>>5]=0; aRr[i]=R; aRd[i]=d.length===0?askD0:d; return; }
  if(d!==null){ const W=R.w; let m=0; if(askDt.length<d.length+n)askDt=askGrowI(askDt,d.length+n); const o=askDt; for(let q=0;q<d.length;q++){ const k=d[q]; if((M[k>>5]>>>(k&31)&1)===0)o[m++]=k; } for(let q=0;q<n;q++){ const k=u[q], f=k>>5; if(f>=W.length||(W[f]>>>(k&31)&1)===0)o[m++]=k; } if(m<=2*lim){ aRr[i]=R; aRd[i]=m===0?askD0:o.slice(0,m); if(K!==null)K.R=R; for(let q=0;q<n;q++)M[u[q]>>5]=0; return; } }
  const w=new Uint32Array(askHi); if(K!==null)w.set(K.w); for(let q=0;q<n;q++){ const k=u[q]; w[k>>5]|=1<<(k&31); M[k>>5]=0; } R={w,g,c:0,t:0,n:0,gz:0,nl:null,lk:askLook}; if(K!==null)K.R=R; if(askRs.length>=16)askRs.shift(); askRs.push(R); aRr[i]=R; aRd[i]=askD0; }   /* a row: what trunk K does and the n places in askUt (marked in askRm), against the parent's reference if it is near enough, or as a new one */'''+s[j:]
# evaluation
i=s.index("function askEval(i){"); j=s.index("const ASK_TR=24;",i); 
s=s[:i]+r'''function askEval(i,ref){ const g0=aRg[i], lb=g0*ASK_M, p=aProg[i]; if(p===null){ aRr[i]=askE0; aRd[i]=askD0; aSum[i]=0; aN[i]=0; return; } if(askDirty[g0])askTable(g0); const V=askVer[g0]; let sum=0, n=0, j=0; const B=p.b!==undefined?p.b:askChunk(p);
  if(p.u!==null){ const u=p.u, f=p.f; let d=u.k; while(d!==null&&d.j>f)d=d.up; if(f-(d===null?0:d.j)>=ASK_TR){ const K={B:B.slice(0,f-2),j:f-2,up:d,g:-1,v:0,w:null,s:0,n:0,lk:-1,nw:null}; if(u.k===d)u.k=K; d=K; } p.k=d; p.u=null; }
  let K=null; if(p.k!==null){ K=askTrunk(p.k,g0,V); sum=K.s; n=K.n; j=K.j; } const T=K===null?askE0.w:K.w, M=askRm, tn=T.length; let m=0;
  for(;j<B.length;j++){ const z=B[j], H=z.v===V?z.h:askHits(z,g0); for(let q=0, e=H.length;q<e;q++){ const k=H[q], f=k>>5, b=1<<(k&31); if((M[f]&b)===0&&(f>=tn||(T[f]&b)===0)){ M[f]|=b; if(m===askUt.length)askUt=askGrowI(askUt,m+1); askUt[m++]=k; sum+=askGr[lb+k]; n++; } } }
  askRowSet(i,K,m,g0,V,ref); aSum[i]=sum; aN[i]=n; } '''+s[j:]
i=s.index("function askCopy(w,r){"); j=s.index("\n",i); s=s[:i]+"function askCopy(w,r){ aRr[w]=aRr[r]; aRd[w]=aRd[r]; aSum[w]=aSum[r]; aN[w]=aN[r]; }"+s[j:]
r("if(f>ASK_FW)askRoom(f); if(f>askHi)askHi=f;","if(f>askHi)askHi=f;")
r("if(q===aProg[from])askCopy(i,from); else askEval(i); }","if(q===aProg[from])askCopy(i,from); else askEval(i,aRr[from]); }")
r("if(q===aProg[pa])askCopy(i,pa); else askEval(i); }","if(q===aProg[pa])askCopy(i,pa); else askEval(i,aRr[pa]); }")
r("const b=best[k]*ASK_FW; let w=0;","const Y=askRowOf(best[k]); let w=0;"); r("let v=aCan[b+f]|0; while(v!==0){ const t=v&-v, q=f*32+31-Math.clz32(t); w+=","let v=Y[f]|0; while(v!==0){ const t=v&-v, q=f*32+31-Math.clz32(t); w+=")
i=s.index("function askCount(L,c,F){"); j=s.index("function askNews(L,g){",i)
s=s[:i]+r'''function askCount(L,c,F){ const t=++askRt, Q=[], M=askRm; for(const i of L){ const R=aRr[i]; if(R.t!==t){ R.t=t; R.n=0; Q.push(R); } R.n++; } if(F)for(const f of F)M[f]=1; const e=F?F.length:askHi; for(const R of Q){ const n=R.n, W=R.w, m=W.length; for(let q=0;q<e;q++){ const f=F?F[q]:q; if(f>=m)continue; let v=W[f]|0; while(v!==0){ const b=v&-v; c[f*32+31-Math.clz32(b)]+=n; v^=b; } } }
  for(const i of L){ const D=aRd[i], W=aRr[i].w, m=W.length; for(let q=0;q<D.length;q++){ const k=D[q], f=k>>5; if(F&&M[f]===0)continue; c[k]+=f<m&&(W[f]>>>(k&31)&1)!==0?-1:1; } } if(F)for(const f of F)M[f]=0; }
function askDrop(L,Bk){ const G=askGone.concat(askGoneN), t=++askRt, M=askRm, Q=[]; askGoneN.length=0; for(const k of G)M[k>>5]|=1<<(k&31); for(const i of L){ const R=aRr[i]; if(R!==askE0&&R.t!==t){ R.t=t; R.lk=askLook; R.n=R.gz=0; Q.push(R); const W=R.w; for(const k of G) if((k>>5)<W.length&&(W[k>>5]>>>(k&31)&1)!==0){ R.n++; R.gz+=askGr[Bk+k]; } } } if(G.length===0)return;
  for(const i of L){ const R=aRr[i], D=aRd[i], W=R.w; if(R===askE0)continue; let n=R.n, z=R.gz, h=0; for(let q=0;q<D.length;q++){ const k=D[q], f=k>>5; if((M[f]>>>(k&31)&1)===0)continue; h++; if(f<W.length&&(W[f]>>>(k&31)&1)!==0){ n--; z-=askGr[Bk+k]; } else { n++; z+=askGr[Bk+k]; } } if(h>0)aRd[i]=D.filter(k=>(M[k>>5]>>>(k&31)&1)===0); if(n!==0){ aN[i]-=n; aSum[i]-=z; } }
  for(const R of Q)if(R.n>0){ const W=R.w; for(const k of G) if((k>>5)<W.length)W[k>>5]&=~(1<<(k&31)); R.c++; } for(const k of G)M[k>>5]=0; }
'''+s[j:]
r("if(askOn[K]===0)","if(askOn[K]===0)",s.count("if(askOn[K]===0)"))
r("askGoneC.push(k); askGoneZ.push(askGr[K]); askGone.push(k); } askOn[K]=0;","askGoneC.push(k); askGoneZ.push(askGr[K]); askGone.push(k); } else askGoneN.push(k); askOn[K]=0;")
r("for(const i of L){ const f=same.get(aProg[i]); if(f===undefined){ askEval(i);","for(const i of L){ const f=same.get(aProg[i]); if(f===undefined){ askEval(i,aRr[i]);")
i=s.index("    put=(i,b,w)=>{"); j=s.index("function askGrow(){",i)
s=s[:i]+r'''    M=askRm, t=++askRt; let m=0, bare=null; const put=w=>{ for(let q=0;q<w.length;q++){ const k=w[q], f=k>>5, b=1<<(k&31); if((M[f]&b)===0){ M[f]|=b; if(m===askUt.length)askUt=askGrowI(askUt,m+1); askUt[m++]=k; } } };
  for(const i of L){ const p=aProg[i]; if(p===null)continue; const B=p.b!==undefined?p.b:askChunk(p); let j=0; m=0; if(p.k!==null){ put(trunk(p.k)); j=p.k.j; } for(;j<B.length;j++)put(of(B[j])); if(aRr[i]===askE0){ if(bare===null)bare={w:askE0.w,g,c:0,t:0,n:0,gz:0,nl:null,lk:askLook}; aRr[i]=bare; } const u=askUt, R=aRr[i]; for(let q=0;q<m;q++){ aSum[i]+=askGr[lb+u[q]]; aN[i]++; }
    if(R.t!==t){ R.t=t; R.nl=u.slice(0,m); if(m>0){ if(R.w.length<askHi){ const w=new Uint32Array(askHi); w.set(R.w); R.w=w; } const W=R.w; for(let q=0;q<m;q++)W[u[q]>>5]|=1<<(u[q]&31); R.c++; } }
    else { const W=R.w, E=R.nl, D=aRd[i]; let n=0; if(askDt.length<E.length+m)askDt=askGrowI(askDt,E.length+m); const o=askDt; for(let q=0;q<E.length;q++){ const k=E[q]; if((M[k>>5]>>>(k&31)&1)===0)o[n++]=k; } for(let q=0;q<m;q++){ const k=u[q], f=k>>5; if(f>=W.length||(W[f]>>>(k&31)&1)===0)o[n++]=k; } if(n>0){ const a=new Int32Array(D.length+n); a.set(D); a.set(o.subarray(0,n),D.length); aRd[i]=a; if(a.length>4*askLmt()){ const Y=askRowOf(i).slice(0,askHi); aRr[i]={w:Y,g,c:0,t,n:0,gz:0,nl:u.slice(0,m),lk:askLook}; aRd[i]=askD0; } } }
    for(let q=0;q<m;q++)M[u[q]>>5]=0; } if(U)for(const k of askGoneC)dGo[k]=0; }   /* the first who has a reference puts what is new to the lists in it as that creature has it, and the others note where they differ */
'''+s[j:]
r("askHi=0; askAt[0].clear();","askHi=0; askRowsOff(); askAt[0].clear();")
r("if(askHi>0)for(let i=0;i<CAP;i++)aCan.fill(0,i*ASK_FW,i*ASK_FW+askHi); askHi=0;","askRowsOff(); askHi=0;")
# registers kept at one block in 64: the same speed and 24 MB less; at one in 128 a tick is a tenth dearer
r("const askEvery=()=>askOW>=512?31:7;","const askEvery=()=>askOW>=512?63:7;")
left=[m.start() for m in re.finditer(r"\baCan\b|ASK_FW|askRoom",s)]; print("still named at",[s[x-40:x+60].replace("\n"," ") for x in left])
if len(sys.argv)>3: r("function askGrow(){","function askRowCheck(){ let bad=0; for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&!askDirty[aRg[i]]){ const g=aRg[i], p=aProg[i], W=new Uint32Array(askHi); for(const z of p.b)for(const k of (z.v===askVer[g]?z.h:askHits(z,g)))W[k>>5]|=1<<(k&31); const Y=askRowOf(i); let n=0, x=0, y=0; for(let f=0;f<askHi;f++)if(Y[f]!==W[f])n++; for(let k=0;k<askHi*32;k++)if(W[k>>5]>>>(k&31)&1){ x++; y+=askGr[g*ASK_M+k]; } if(n||x!==aN[i]||y!==aSum[i])bad++; } return bad; }\nfunction askGrow(){")
open(sys.argv[2],'w').write(s)
