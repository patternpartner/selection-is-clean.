#!/usr/bin/env python3
# #756: A CIRCUIT'S LIST OF BLOCKS IN SHARED PIECES.  python3 chain.py engine.html out.html
# A circuit of 714,000 instructions is a list of 5,000 blocks, and every copy made a new list of all of them: 9.3 M places held by the living of one universe, and megabytes a tick thrown away. A list is now pieces of 64 places (askBl), and a copy shares every piece before its first change.
import sys,re
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("function askAtB(B,f){",r'''/* #756: A LIST OF BLOCKS IN SHARED PIECES of 64. at(j) is the j-th block; pre(f,L) a new list of the first f and then those of L, which shares every whole piece before f; slice a plain array. Never changed once made. A plain array answers at() too, and stands in for one while a circuit is being cut */
class askBl{ constructor(c,n){ this.c=c; this.length=n; } at(j){ return this.c[j>>6][j&63]; } pre(f,L){ const h=f>>6, m=f&63, c=this.c.slice(0,h), n=f+(L===null?0:L.length); let p=m>0?this.c[h].slice(0,m):[]; if(L!==null)for(let q=0;q<L.length;q++){ if(p.length===64){ c.push(p); p=[]; } p.push(L[q]); } if(p.length>0)c.push(p); return new askBl(c,n); }
  slice(a,b){ const n=Math.min(b===undefined?this.length:b,this.length), o=[]; for(let j=a;j<n;j++)o.push(this.c[j>>6][j&63]); return o; } map(f){ return new askBl(this.c.map(p=>p.map(f)),this.length); } [Symbol.iterator](){ const c=this.c, n=this.length; let j=0; return {next(){ if(j<n){ const v=c[j>>6][j&63]; j++; return {value:v,done:false}; } return {value:undefined,done:true}; }}; } }
const askBl0=new askBl([],0); function askSkip(A,B){ const a=A.c, b=B.c; let k=0; while(k<a.length&&k<b.length&&a[k]===b[k])k++; return Math.min(k*64,A.length,B.length); }   /* places two lists surely have in common: whole pieces they share */
function askAtB(B,f){''')
r("if(k<B.length&&B[k].e!==null)return askGo(B,k,f,B[k].e); if(B[k-1].x!==null)return askGo(B,k,f,B[k-1].x); } }","if(k<B.length&&B.at(k).e!==null)return askGo(B,k,f,B.at(k).e); if(B.at(k-1).x!==null)return askGo(B,k,f,B.at(k-1).x); } }")
r("askPutR(e); for(;k<f;k++)for(const x of B[k].o)askStep(x); return askSnap(); }","askPutR(e); for(;k<f;k++)for(const x of B.at(k).o)askStep(x); return askSnap(); }")
r("((j&M)===0?K:D).add(B[j]); }","((j&M)===0?K:D).add(B.at(j)); }"); r("{ c+=B[--q].o.length; K.add(B[q]); } };","{ const z=B.at(--q); c+=z.o.length; K.add(z); } };")
r("while(f<n&&f<B.length&&T[f-lo]===B[f])f++; const f0=askF=f, out=[]; let i=f>0?B[f-1].j:askS0,","while(f<n&&f<B.length&&T[f-lo]===B.at(f))f++; const f0=askF=f, out=[]; let i=f>0?B.at(f-1).j:askS0,")
r("const A=B.slice(0,f0).concat(out); return askAtB(A,A.length); };","const A=B.pre(f0,out); return askAtB(A,A.length); };"); r("if(first&&e===null&&f<B.length)e=B[f].e;","if(first&&e===null&&f<B.length)e=B.at(f).e;")
r("  if(f0===0)return out; const R=new Array(f0+out.length); for(let q=0;q<f0;q++)R[q]=B[q]; for(let q=0;q<out.length;q++)R[f0+q]=out[q]; return R; }","  return B.pre(f0,out); }")
r("P.raw=null; return P.b=out; }","P.raw=null; return P.b=askBl0.pre(0,out); }")
r("for(const B=K.B;j<K.j;j++){ const z=B[j], H=z.v===V","for(const B=K.B;j<K.j;j++){ const z=B.at(j), H=z.v===V"); r("for(;j<B.length;j++){ const z=B[j], H=z.v===V","for(;j<B.length;j++){ const z=B.at(j), H=z.v===V")
r("const K={B:B.slice(0,f-2),j:f-2,","const K={B:B.pre(f-2,null),j:f-2,")
r("while(k>0&&f>p.length-n)f-=B[--k].o.length; askPutR(askAtB(B,k));","while(k>0&&f>p.length-n)f-=B.at(--k).o.length; askPutR(askAtB(B,k));"); r("k<B.length;k++)for(const x of B[k].o){ askStep(x); if(q>=rec)","k<B.length;k++)for(const x of B.at(k).o){ askStep(x); if(q>=rec)")
r("const z=k<eL?eB[k]:eT[k-eL];","const z=k<eL?eB.at(k):eT[k-eL];")
r("function askWas(B,y,n){ if(y>n>>1){ let k=B.length-1, f=n-B[k].o.length; while(k>0&&y<f)f-=B[--k].o.length; return B[k].o[y-f]; } for(const z of B){ if(y<z.o.length)return z.o[y]; y-=z.o.length; } return 4; }","function askWas(B,y,n){ if(y>n>>1){ let k=B.length-1, f=n-B.at(k).o.length; while(k>0&&y<f)f-=B.at(--k).o.length; return B.at(k).o[y-f]; } for(let k=0;k<B.length;k++){ const z=B.at(k); if(y<z.o.length)return z.o[y]; y-=z.o.length; } return 4; }")
r("askMg[0]++; let f=0; while(f<A.length&&f<B.length&&(A[f]===B[f]||askSameO(A[f].o,B[f].o)))f++;","askMg[0]++; let f=askSkip(A,B); while(f<A.length&&f<B.length&&(A.at(f)===B.at(f)||askSameO(A.at(f).o,B.at(f).o)))f++;")
r("for(let q=f;q<X.length;q++){ n+=X[q].o.length; if(n>L)return null; }","for(let q=f;q<X.length;q++){ n+=X.at(q).o.length; if(n>L)return null; }"); r("for(let q=f;q<X.length;q++){ o.set(X[q].o,n); n+=X[q].o.length; } return o; }","for(let q=f;q<X.length;q++){ o.set(X.at(q).o,n); n+=X.at(q).o.length; } return o; }")
r("if(j<0)return true; const z=A[j]; for(let d=-4;d<=4;d++) if(B[j+d]===z)return true; return false; }","if(j<0)return true; const z=A.at(j); for(let d=-4;d<=4;d++) if(j+d>=0&&j+d<B.length&&B.at(j+d)===z)return true; return false; }")
r("for(const k of of(K.B[j]))o.push(k);","for(const k of of(K.B.at(j)))o.push(k);")
s,n=re.subn(r"for\(;j<B\.length;j\+\+\)put\((i,b,)?of\(B\[j\]\)\);",lambda m:"for(;j<B.length;j++)put("+(m.group(1) or "")+"of(B.at(j)));",s); assert n==1,n
r("while(i<A.length&&x===A[i].o.length){ i++; x=0; } while(j<B.length&&y===B[j].o.length){ j++; y=0; }","while(i<A.length&&x===A.at(i).o.length){ i++; x=0; } while(j<B.length&&y===B.at(j).o.length){ j++; y=0; }")
r("if(a===b)return 0; let i=0, j=0, x=0, y=0;","if(a===b)return 0; let i=askSkip(A,B), j=i, x=0, y=0;"); r("if(x===0&&y===0&&A[i]===B[j]){ i++; j++; continue; } const o=A[i].o, p=B[j].o,","if(x===0&&y===0&&A.at(i)===B.at(j)){ i++; j++; continue; } const o=A.at(i).o, p=B.at(j).o,")
r("for(;k<p.b.length;k++){ const o=p.b[k].o;","for(;k<p.b.length;k++){ const o=p.b.at(k).o;"); r("while(k<A.length&&k<B.length&&A[k]===B[k])P+=A[k++].o.length;","while(k<A.length&&k<B.length&&A.at(k)===B.at(k))P+=A.at(k++).o.length;")
r("for(let q=0;q<B.length;q++){ const z=B[q]; if(O!==null&&q<O.length&&O[q]===z)con","for(let q=0;q<B.length;q++){ const z=B.at(q); if(O!==null&&q<O.length&&O.at(q)===z)con")
# the drawing
r("for(let j=k;j<B.length;j++)for(let q=0;q<B[j].a.length;q++)wants.push(askAt[ASK_RG>1?G:0].has((B[j].a[q]>>>0)*2097152+B[j].b[q]));","for(let j=k;j<B.length;j++){ const z=B.at(j); for(let q=0;q<z.a.length;q++)wants.push(askAt[ASK_RG>1?G:0].has((z.a[q]>>>0)*2097152+z.b[q])); }"); r("for(;k<B.length;k++)for(const x of B[k].o){ askStep(x); if((x&15)===3&&wants","for(;k<B.length;k++)for(const x of B.at(k).o){ askStep(x); if((x&15)===3&&wants")
i=s.index("class askBl{"); j=s.index("function askLoad(A)"); 
for l in s[i:j].split("\n")[4:]:
    for m in re.finditer(r"\b(eB|B|A|O)\[(?!q\]=|n\]=|n\+\+\])[^\]]{1,8}\]",l): print("left:",l[max(0,m.start()-60):m.end()+30])
open(sys.argv[2],'w').write(s)
