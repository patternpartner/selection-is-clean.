#!/usr/bin/env python3
# #751: THE SAME CIRCUITS, AT A COST THAT DOES NOT GROW WITH THEM. A look changes some hundreds of asks; the list's index, what every block does, what every trunk does and the open places were all worked out again from nothing.  python3 flat.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# --- the index: what went is struck out, what came is put in
r("askDirty[g]=false; askVer[g]=++askVn; }","askDirty[g]=false; askVer[g]=++askVn; askHu[g]=askAt[g].size; }\n"+
"""/* #751: A LOOK COSTS WHAT CHANGED IN IT. Some hundreds of asks come and go between two looks and a list holds a quarter of a million: askTableUp strikes out what went (askGoneY their keys) and puts in what came, and leaves both where askDelta and askNews find them. dGo marks the places that went, dA dB dV a small table of what came, askPv the version before.
   Only askNews may use the difference, for what living creatures carry; everything else is looked up in full, as before */
const askHu=askEach(()=>0), askGoneY=[], askGoneC=[], askGoneZ=[], dGo=new Uint8Array(ASK_ON?ASK_M:0); let dA=new Int32Array(ASK_ON?4096:0), dB=new Int32Array(ASK_ON?4096:0), dV=new Int32Array(ASK_ON?4096:0), askClean=false, askPv=-1;
function askTableUp(g){ const lb=g*ASK_M, L=askHv[g].length; if((askHu[g]+askCame.length)*3>L||askAt[g].size*4>L)return false; const A=askHa[g], B=askHb[g], V=askHv[g], K=L-1; for(const key of askGoneY){ const lo=key%2097152, hi=((key-lo)/2097152)|0; let x=(hi^lo)&K; while(V[x]!==0&&(A[x]!==hi||B[x]!==lo))x=(x+1)&K; if(V[x]!==0)B[x]=-1; }
  let n=4096; while(n<askCame.length*4)n*=2; if(dV.length<n){ dA=new Int32Array(n); dB=new Int32Array(n); dV=new Int32Array(n); } else dV.fill(0); const D=dV.length-1; for(const k of askCame){ const key=askKy[lb+k], lo=key%2097152, hi=((key-lo)/2097152)|0; let x=(hi^lo)&K; while(V[x]!==0)x=(x+1)&K; A[x]=hi; B[x]=lo; V[x]=k+1; askHu[g]++; let y=(hi^lo)&D; while(dV[y]!==0)y=(y+1)&D; dA[y]=hi; dB[y]=lo; dV[y]=k+1; }
  askPv=askVer[g]; askDirty[g]=false; askVer[g]=++askVn; return true; }
function askDelta(z,g){ const A=z.a, B=z.b, D=dV.length-1, H=z.h; let w=null; if(askGoneC.length>0){ let q=0; const e=H.length; while(q<e&&dGo[H[q]]===0)q++; if(q<e)z.h=H.filter(k=>dGo[k]===0); } for(let q=0, e=A.length;q<e;q++){ const h=A[q], lo=B[q]; let y=(h^lo)&D, k; while((k=dV[y])!==0&&(dA[y]!==h||dB[y]!==lo))y=(y+1)&D; if(k!==0){ if(w===null)w=[]; w.push(k-1); } } if(w!==null){ const o=new Int32Array(z.h.length+w.length); o.set(z.h); o.set(w,z.h.length); z.h=o; } z.v=askVer[g]; return w; }""")
# --- the news
i=s.index("  if(askCame.length===0)return; if(askDirty[g])askTable(g); const V=askVer[g]"); j=s.index("function askGrow(){",i)
s=s[:i]+"""  if(askCame.length===0)return; const U=askClean&&askDirty[g]&&askTableUp(g); if(askDirty[g])askTable(g); const V=askVer[g], lb=g*ASK_M, none=[], is=U?null:new Uint8Array(ASK_M); if(U)for(const k of askGoneC)dGo[k]=1; else for(const k of askCame)is[k]=1;
  const of=z=>{ if(z.l===V)return z.n; let w; if(U&&z.v===askPv)w=askDelta(z,g)||none; else { const H=z.v===V?z.h:askHits(z,g); w=none; if(U){ for(let q=0;q<H.length;q++){ const k=H[q]; if(askBorn[lb+k]===askLook&&askMast[lb+k]===0){ if(w===none)w=[]; w.push(k); } } } else for(let q=0;q<H.length;q++) if(is[H[q]]!==0){ if(w===none)w=[]; w.push(H[q]); } } z.l=V; return z.n=w; };
  const trunk=K=>{ if(K.lk===V)return K.nw; const o=K.up===null?[]:trunk(K.up).slice(); for(let j=K.up===null?0:K.up.j;j<K.j;j++)for(const k of of(K.B[j]))o.push(k); K.lk=V; K.nw=o; if(U&&K.v===askPv&&K.g===g){ let w=K.w, s=K.s, n=K.n; if(w.length!==askHi){ w=new Uint32Array(askHi); w.set(K.w); } for(let q=0;q<askGoneC.length;q++){ const k=askGoneC[q], f=k>>5, m=1<<(k&31); if((w[f]&m)!==0){ w[f]&=~m; s-=askGoneZ[q]; n--; } } for(let q=0;q<o.length;q++){ const k=o[q], f=k>>5, m=1<<(k&31); if((w[f]&m)===0){ w[f]|=m; s+=askGr[lb+k]; n++; } } K.w=w; K.s=s; K.n=n; K.v=V; } return o; },
    put=(i,b,w)=>{ for(let q=0;q<w.length;q++){ const k=w[q], f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; aSum[i]+=askGr[lb+k]; aN[i]++; } } };
  for(const i of L){ const p=aProg[i]; if(p===null)continue; const b=i*ASK_FW, B=p.b!==undefined?p.b:askChunk(p); let j=0; if(p.k!==null){ put(i,b,trunk(p.k)); j=p.k.j; } for(;j<B.length;j++)put(i,b,of(B[j])); } if(U)for(const k of askGoneC)dGo[k]=0; }
"""+s[j:]
# --- the look: only the words with an open ask in them
r("function askPut(K,key,gr,sp,mast,born){","const askOw=new Uint16Array(ASK_ON?(ASK_MM>>5)+1:0), askLow=askEach(()=>0); let askCb=new Int32Array(0);   /* #751: how many open asks in each 32 places; the lowest place of a list that may be free; the counts of a look */\nfunction askPut(K,key,gr,sp,mast,born){ if(mast===0)askOw[K>>5]++;")
r("c=new Int32Array(E); { let W=null; if(!shw){ W=[]; for(let f=0;f<askHi;f++)for(let k=Bk+f*32, e=k+32;k<e;k++) if(askOn[k]!==0&&askMast[k]===0){ W.push(f); break; } } askCount(near,c,W); }",
  "c=askCb.length>=E?askCb:(askCb=new Int32Array(E+8192)), W=[]; c.fill(0,0,E); for(let f=0;f<askHi;f++) if(askOw[(Bk>>5)+f]!==0)W.push(f); askCount(near,c,shw?null:W);")
r("askFull=false; for(let k=0;k<E;k++){ const K=Bk+k; if(!askOn[K]||askMast[K]!==0)continue; if(c[k]>=0.1*al&&al>=50)askMast[K]=++askN; else if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){ const y=askKy[K]; askGone.push(k); askOn[K]=0;",
  "askFull=false; askClean=!askDirty[g]; askGoneY.length=askGoneC.length=askGoneZ.length=0; for(let qf=0;qf<W.length;qf++)for(let k=W[qf]*32, ke=k+32;k<ke;k++){ const K=Bk+k; if(!askOn[K]||askMast[K]!==0)continue; if(c[k]>=0.1*al&&al>=50){ askMast[K]=++askN; askOw[K>>5]--; } else if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){ const y=askKy[K]; askGoneY.push(y); if(c[k]>0){ askGoneC.push(k); askGoneZ.push(askGr[K]); askGone.push(k); } askOn[K]=0; askOw[K>>5]--; if(k<askLow[g])askLow[g]=k;")
r("open<ASK_OPEN){ askFree=0; askFill(near);","open<ASK_OPEN){ askFree=askLow[g]; askFill(near);")
r("while(k<ASK_M&&askOn[B+k])k++; askFree=k;","while(k<ASK_M&&askOn[B+k])k++; askFree=askLow[g]=k;")
r("askOn.fill(0); askMast.fill(0); if(askHi>0)","askOn.fill(0); askMast.fill(0); askOw.fill(0); askLow.fill(0); if(askHi>0)")
# --- a copy touches the end of a list of thousands of blocks: a window on it, not the list
i=s.index("function askEd(L,y,del,x,e){"); j=s.index("const ASK_INSN=",i)
s=s[:i]+"""/* #751: a circuit being changed is its parent's blocks B up to eL and then eT, blocks and bare instructions; edits are nearly all at the end, and the whole list was copied three times for each. eFind says which block holds place y (eK, and where in it: eY), counted from the nearer end of e instructions */
let eB=null, eL=0, eT=null, eK=0, eY=0; const eAt=k=>{ const z=k<eL?eB[k]:eT[k-eL]; return z.o!==undefined?z.o:z; };
function eOpen(B){ eB=B; eL=B.length; eT=[]; } function eFind(y,e){ const n=eL+eT.length; if(y>e>>1){ let k=n-1, f=e-eAt(k).length; while(k>0&&y<f){ k--; f-=eAt(k).length; } eK=k; eY=y-f; } else { let k=0, f=0; for(;k<n-1;k++){ const l=eAt(k).length; if(y<f+l)break; f+=l; } eK=k; eY=y-f; } }
function askEd(y,del,x,e){ if(eL+eT.length===0){ eT.push(Uint16Array.from(x)); return; } eFind(y,e); const k=eK, a=eY, o=eAt(k), n=new Uint16Array(o.length-del+x.length); n.set(o.subarray(0,a)); n.set(x,a); n.set(o.subarray(a+del),a+x.length); if(k<eL){ eT=eT.length===0?eB.slice(k,eL):eB.slice(k,eL).concat(eT); eL=k; } eT[k-eL]=n; }   /* at place y take del out and put x in */
"""+s[j:]
i=s.index("function askMut(p){"); j=s.index("let __askB=0, askNb=0; function askBirth",i); b=s[i:j]
def q(a,c,n=1):
    global b; assert b.count(a)==n,(b.count(a),a); b=b.replace(a,c)
q("let L=null, e=p.length;","let L=false, e=p.length;"); q("if(L===null)L=B.slice();","if(!L){ L=true; eOpen(B); }",4)
q("askEd(L,q,1,[(askAt1(B,q)&~(15<<sh))|(v<<sh)],e)","{ const w=askWas(B,q,p.length); askEd(q,1,[(w&~(15<<sh))|(v<<sh)],e); }")
q("askEd(L,y,0,z,e)","askEd(y,0,z,e)"); q("askEd(L,(aR()*e)|0,1,[],e)","askEd((aR()*e)|0,1,[],e)")
q("{ let k=0, y=f, o; for(;k<L.length;k++){ o=L[k].o!==undefined?L[k].o:L[k]; if(y<o.length)break; y-=o.length; } for(let q=0;q<l;q++){ while(y>=o.length){ o=L[++k]; if(o.o!==undefined)o=o.o; y=0; } x.push(o[y++]); } }","{ eFind(f,e); let k=eK, y=eY, o=eAt(k); for(let q=0;q<l;q++){ while(y>=o.length){ o=eAt(++k); y=0; } x.push(o[y++]); } }")
q("askEd(L,askSpot(e),0,x,e)","askEd(askSpot(e),0,x,e)"); q("if(L===null)return p;","if(!L)return p;"); q("b:askChain(L,B)","b:askChain(eT,B,eL)")
s=s[:i]+"function askWas(B,y,n){ if(y>n>>1){ let k=B.length-1, f=n-B[k].o.length; while(k>0&&y<f)f-=B[--k].o.length; return B[k].o[y-f]; } for(const z of B){ if(y<z.o.length)return z.o[y]; y-=z.o.length; } return 4; }   /* what the parent has at place y */\n"+b+s[j:]
r("const L=A.slice(0,f); for(let q=0;q<o.length;q+=ASK_BL)L.push(","const L=[]; for(let q=0;q<o.length;q+=ASK_BL)L.push("); r("b:askChain(L,A)","b:askChain(L,A,f)")
i=s.index("let askF=0; function askChain(L,B){"); j=s.index("   /* L: blocks, and bare instructions where something changed */",i)
s=s[:i]+"""let askF=0; function askChain(T,B,lo){ const n=lo+T.length; let f=lo; while(f<n&&f<B.length&&T[f-lo]===B[f])f++; const f0=askF=f, out=[]; let i=f>0?B[f-1].j:askS0, e=null; const at=()=>{ if(e!==null)return e; if(out.length===0)return askAtB(B,f0); const A=B.slice(0,f0).concat(out); return askAtB(A,A.length); }; for(let first=true;f<n;f++){ const z=T[f-lo]; if(z.o!==undefined&&z.i===i){ out.push(z); i=z.j; e=z.x; continue; } const o=z.o!==undefined?z.o:z; if(o.length===0)continue; if(first&&e===null&&f<B.length)e=B[f].e; first=false; if(o.length<=ASK_BL){ const k=askBlock(o,at(),i,f===n-1); out.push(k); e=k.x; i=k.j; } else { const m=f===n-1?o.length-48:o.length>>1, k=askBlock(o.slice(0,m),at(),i), l=askBlock(o.slice(m),k.x,k.j,f===n-1); out.push(k,l); e=l.x; i=l.j; } }
  if(f0===0)return out; const R=new Array(f0+out.length); for(let q=0;q<f0;q++)R[q]=B[q]; for(let q=0;q<out.length;q++)R[f0+q]=out[q]; return R; }"""+s[j:]
r("uni=ASK_RG>1&&shw?new Set():null;","uni=ASK_RG>1&&shw&&(askN<60000||(askLook&31)===1||tEv.aUni===undefined)?new Set():null;")
r("if(shw)for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++; if(uni!==null&&al>=50)uni.add(askKy[Bk+k]); }","if(shw)for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++; if(uni!==null&&al>=50)uni.add(askKy[Bk+k]); }")
# --- the walls: a list of 262,112 places and a circuit of a million would have been met after some fifteen hours
s=s.replace("Math.min(262112,","Math.min(524256,").replace("__tk('__TASK_ASKLIST',262112)","__tk('__TASK_ASKLIST',524256)"); r("__tk('__TASK_ASKCAP',1000000)","__tk('__TASK_ASKCAP',4000000)")
open(sys.argv[2],'w').write(s)
