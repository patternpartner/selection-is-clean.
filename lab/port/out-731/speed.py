# #731: the circuits' time, for the same world bit for bit. python3 speed.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("function askChain(L){ const out=[]; let e=askR0; for(const z of L){","""/* #731: THE SAME CIRCUITS FOR LESS. B: the parent's blocks, of which L is an edited copy; the blocks before the first edit stand as they are, and askF says how many */
let askF=0; function askChain(L,B){ let f=0; while(f<L.length&&f<B.length&&L[f]===B[f])f++; askF=f; const out=B.slice(0,f); let e=f>0?B[f-1].x:askR0; for(;f<L.length;f++){ const z=L[f];""")
r("return L===null?p:{length:e,b:askChain(L),raw:null}; }","if(L===null)return p; const c={length:e,b:askChain(L,B),raw:null,k:null,u:p,f:0}; c.f=askF; return c; }")
r("""let sum=0, n=0;
  for(const z of p.b!==undefined?p.b:askChunk(p)){ const H=z.v===V?z.h:askHits(z,g0); for(let q=0,""","""let sum=0, n=0, j=0; const B=p.b!==undefined?p.b:askChunk(p);
  /* #731: a child does what its parent's first blocks do; that part is worked out once for a parent's children (k: the first j blocks, for region g and list version v) */
  let c=p.k||null, mk=-1; if(c===null||c.v!==V||c.g!==g0){ c=null; if(p.u){ const f=p.f, d=p.u.k||null; if(d!==null&&d.v===V&&d.g===g0&&d.j<=f)p.k=c=d; else if(f>8&&f*2>=B.length)mk=f-2; } } if(c!==null){ aCan.set(c.w,b); sum=c.s; n=c.n; j=c.j; }
  for(;j<B.length;j++){ if(j===mk){ p.k=p.u.k={g:g0,v:V,j,w:aCan.slice(b,b+askHi),s:sum,n}; } const z=B[j], H=z.v===V?z.h:askHits(z,g0); for(let q=0,""")
r("  aSum[i]=sum; aN[i]=n; }   /* #726","  p.u=null; aSum[i]=sum; aN[i]=n; }   /* #726")
r("function askMk(a){ return {length:a.length,b:undefined,raw:a}; }","function askMk(a){ return {length:a.length,b:undefined,raw:a,k:null,u:null,f:0}; }")
# a block that follows the one just run finds the registers as they should be
r("I=askNI; r.set(e); let n=0;","I=askNI; if(e!==askRx||r!==askRr)r.set(e); let n=0;")
r("  return {o,e,x:r.slice(),a:A.slice(0,n),b:B.slice(0,n),v:0,h:null}; }","  askRx=r.slice(); askRr=r; return {o,e,x:askRx,a:A.slice(0,n),b:B.slice(0,n),v:0,h:null}; }")
r("function askBlock(o,e){","let askRx=null, askRr=null; function askBlock(o,e){")
r("for(let k=8;k<W;k++)r[d+k]=~(r[s+k]&r[t+k]); }","for(let k=8;k<W;k+=8){ const D=d+k, S=s+k, T=t+k; r[D]=~(r[S]&r[T]); r[D+1]=~(r[S+1]&r[T+1]); r[D+2]=~(r[S+2]&r[T+2]); r[D+3]=~(r[S+3]&r[T+3]); r[D+4]=~(r[S+4]&r[T+4]); r[D+5]=~(r[S+5]&r[T+5]); r[D+6]=~(r[S+6]&r[T+6]); r[D+7]=~(r[S+7]&r[T+7]); } }")
r("function askStep(x){ const r=aReg,","function askStep(x){ askRx=null; const r=aReg,")
r("f-=B[--k].o.length; r.set(B[k].e);","f-=B[--k].o.length; askRx=null; r.set(B[k].e);")
open(sys.argv[2],'w').write(s)
