#!/usr/bin/env python3
# #752: KINDS WITHOUT WALLS (TASK_ASKKIN=1, with TASK_ASKRG=1).  python3 kinds.py engine.html out.html
# One list, no regions. A creature learns only from its KIN: a circuit that has the same block as its own at the place G blocks before the shorter one's end. Two lines that have each gone more than G blocks from their common ancestor no longer are, and never will be again: nobody splits them.
# BETWEEN kinds: a newborn's circuit is of the kind that earns most a head among KT askers drawn at random, where a skill's grade is SHARED by all who do it. WITHIN a kind the ablest of ASK_SEX, as ever.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("ASK_M=Math.min(524256,","ASK_M=Math.min((__tk('__TASK_ASKRG',4)|0)>1?524256:2097120,")
s=s.replace("0.1*al","ASK_MIN*al")
r("function askPick(m){ askSec=-1; const b=askPick1(m);","""const ASK_KIN=__tk('__TASK_ASKKIN',0)|0, ASK_KG=__tk('__TASK_ASKKG',24)|0, ASK_KT=__tk('__TASK_ASKKT',3)|0, ASK_KSH=__tk('__TASK_ASKKSH',1)|0, aKd=new Int32Array(ASK_ON?CAP:0), aTg=new Uint8Array(ASK_ON?CAP:0); let kdN=0, kdW=[], kdS=[], kdHist=[], kdSh=true;
function askIsKin(p,q){ if(p===q)return true; const A=p.b!==undefined?p.b:askChunk(p), B=q.b!==undefined?q.b:askChunk(q), j=Math.min(A.length,B.length)-1-ASK_KG; if(j<0)return true; const z=A[j]; for(let d=-4;d<=4;d++) if(B[j+d]===z)return true; return false; }
function askKinds(c){ const R=[], S=[], best=[]; for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null){ let k=0; while(k<R.length&&!askIsKin(aProg[R[k]],aProg[i]))k++; if(k===R.length){ R.push(i); S.push(0); best.push(i); } S[k]++; aKd[i]=k; if(aSum[i]>aSum[best[k]])best[k]=i; } kdN=R.length; kdS=S; kdW=new Float64Array(kdN);
  const cc=c||(()=>{ const c=new Int32Array(askHi*32), L=[]; for(let i=0;i<N;i++) if(palive[i])L.push(i); askCount(L,c,null); return c; })(); for(let k=0;k<kdN;k++){ const b=best[k]*ASK_FW; let w=0; for(let f=0;f<askHi;f++){ let v=aCan[b+f]|0; while(v!==0){ const t=v&-v, q=f*32+31-Math.clz32(t); w+=askGr[q]/(ASK_KSH>0?cc[q]||1:1); v^=t; } } kdW[k]=w; }
  let H=0, T=0; for(const x of S)T+=x; for(const x of S)H-=x/T*Math.log2(x/T); kdAt=-1; tEv.kinds=kdN; tEv.kEff=+Math.pow(2,H).toFixed(2); tEv.kBig=S.filter(x=>x>=0.025*T).length; tEv.kSizes=S.slice().sort((a,b)=>b-a).slice(0,12).join(','); }
let kdL=null, kdA=null, kdAt=-1; function kdLists(){ kdAt=1; kdA=new Int32Array(kdN+1); for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&aKd[i]<kdN)kdA[aKd[i]+1]++; for(let k=0;k<kdN;k++)kdA[k+1]+=kdA[k]; kdL=new Int32Array(kdA[kdN]); const w=kdA.slice(); for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&aKd[i]<kdN)kdL[w[aKd[i]]++]=i; }
function askOfKind(m,k,not){ if(kdAt<0)kdLists(); const a=kdA[k], n=kdA[k+1]-a; if(n<=0)return -1; let b=-1; for(let q=0;q<ASK_SEX;q++){ const i=kdL[a+((aR()*n)|0)]; if(!palive[i]||aKd[i]!==k||aProg[i]===null||aProg[i]===not)continue; if(b<0||aSum[i]>aSum[b])b=i; } return b; }   /* lists of who is of which kind, made again at every batch of copies and after every move of slots */
let askKdOf=-1; function askPickKin(m){ askSec=-1; let k=askKdOf; askKdOf=-1; if(kdN===0)askKinds(null); if(k<0){ let w=-1; for(let q=0;q<ASK_KT;q++){ const i=rAll[(aR()*m)|0]; if(!palive[i])continue; const v=ASK_KT>1?kdW[aKd[i]]:0; if(v>w){ w=v; k=aKd[i]; } } if(k<0)return -1; } const b=askOfKind(m,k,undefined); if(b<0||ASK_MERGE<=0)return b; askSec=askOfKind(m,k,aProg[b]); return b; }
function askPick(m){ if(ASK_KIN)return askPickKin(m); askSec=-1; const b=askPick1(m);""")
r("askDonG=ASK_RG>1&&askCut!==null?aRg[i]:-1; const pa=askPick(m);","askDonG=ASK_RG>1&&askCut!==null?aRg[i]:-1; if(ASK_KIN){ if(kdN===0)askKinds(null); askKdOf=aKd[i]; } const pa=askPick(m);")
r("const q=askKid(pa); aProg[i]=q;","const q=askKid(pa); aProg[i]=q; aKd[i]=aKd[pa]; aTg[i]=aTg[pa];")
r("const q=askKid(from); aProg[i]=q;","const q=askKid(from); aProg[i]=q; aKd[i]=aKd[from]; aTg[i]=aTg[from];")
r("function askMove(w,r){","function askMove(w,r){ aKd[w]=aKd[r]; aTg[w]=aTg[r]; kdAt=-1;")
r("const E=tEv; E.aMast=askN;","const E=tEv; if(ASK_KIN&&shw)askKinds(null); E.aMast=askN;")
r("(A.v>=3?A.rg!==ASK_RG:","(A.v>=3?A.rg!==ASK_RG&&!(ASK_RG===1&&A.rg>1):")
r("askInit=true; askS=A.s|0;","askInit=true; if(ASK_RG===1&&A.rg>1)return askFoldIn(A,ky,am,om); askS=A.s|0;")
r("function askLoad(A){","""function askFoldIn(A,ky,am,om){ askS=A.s|0; askN=A.n|0; askLook=A.lk|0; askOn.fill(0); askMast.fill(0); askOw.fill(0); askLow.fill(0); askHi=0; askAt[0].clear(); askKnown[0].clear(); askDirty[0]=true; askBare(); let k=0; for(let q=0;q<ky.length;q++){ if(!A.on[q])continue; const y=ky[q]; if(askAt[0].has(y)){ const K=askAt[0].get(y); if((am[q]|0)>0&&askMast[K]===0){ askMast[K]=am[q]|0; askOw[K>>5]--; } continue; } askPut(k,y,A.gr[q]|0,A.sp[q]|0,am[q]|0,A.b[q]|0); askAt[0].set(y,k); askKnown[0].add(y); k++; }
  for(const s of A.pk)for(const y of askUnpack(s))askKnown[0].add(y); for(let i=0;i<N;i++) if(palive[i]){ aRg[i]=0; askEval(i); } }   /* #752: four lists into one */
function askLoad(A){""")
r("const ASK_LQ=","const ASK_MIN=__tk('__TASK_ASKMIN',ASK_RG>1?.1:.025); const ASK_LQ=")
# --- a table of what each creature can do that grows as it is needed (one list for all kinds would be half a gigabyte a universe laid out whole)
r("ASK_FW=ASK_M>>5,",""); r("aCan=new Uint32Array(ASK_ON?CAP*ASK_FW:0),",""); r("const aProg=ASK_ON?","let ASK_FW=Math.min(ASK_M>>5,ASK_RG>1?ASK_M>>5:2048), aCan=new Uint32Array(ASK_ON?CAP*ASK_FW:0); function askRoom(f){ let n=ASK_FW; while(n<f)n=(n*1.25+63)&~63; n=Math.min(n,ASK_M>>5); const a=new Uint32Array(CAP*n); for(let i=0;i<CAP;i++)a.set(aCan.subarray(i*ASK_FW,i*ASK_FW+Math.min(ASK_FW,askHi)),i*n); aCan=a; ASK_FW=n; }\nconst aProg=ASK_ON?")
r("const f=((K%ASK_M)>>5)+1; if(f>askHi)askHi=f; }","const f=((K%ASK_M)>>5)+1; if(f>ASK_FW)askRoom(f); if(f>askHi)askHi=f; }")
# --- kinds keep their names: a kind is the one most of its members were in, the larger of two that were one
r("kdN=R.length; kdS=S;","""{ const was=kdId, V=R.map(()=>new Map()); if(was.length>0)for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&kdOld[i]>=0){ const m=V[aKd[i]]; m.set(kdOld[i],(m.get(kdOld[i])||0)+1); }
    const id=new Array(R.length).fill(0), from=new Array(R.length).fill(0), taken=new Set(); for(const k of [...R.keys()].sort((a,b)=>S[b]-S[a])){ let v=-1, c=0; for(const [o,n] of V[k]) if(n>c){ c=n; v=o; } const d=v>=0?was[v]:0; if(d>0&&!taken.has(d)){ id[k]=d; taken.add(d); } else { id[k]=++kdNext; from[k]=d; } } kdId=id;
    let T=0; for(const x of S)T+=x; const now=new Set(id); for(let k=0;k<R.length;k++) if(S[k]>=0.025*T&&!kdEst.has(id[k])){ kdEst.add(id[k]); tEv.kBorn=(tEv.kBorn|0)+1; } for(const d of kdEst) if(!now.has(d)){ kdEst.delete(d); tEv.kDead=(tEv.kDead|0)+1; } }
  kdN=R.length; kdS=S;""")
r("function askKinds(c){","let kdId=[], kdNext=0; const kdEst=new Set(), kdOld=new Int32Array(ASK_ON?CAP:0);\nfunction askKinds(c){ if(kdN>0)kdOld.set(aKd); else kdOld.fill(-1);")
r("if(ASK_KIN&&shw)askKinds(null);","if(ASK_KIN&&shw)askKinds(askCb);")
# --- the screen: a disc for each of the eight largest kinds, along the longer sides, as large as the kind
r("let askPic=null; function askDraw(){ if(!ASK_ON)return; if(askPic===null)askPic=askEach(()=>({c:null,p:null,at:-1,r:0}));","""let askPic=null, askPicAt=-1; function askSlots(){ const K=[...kdId.keys()].filter(k=>kdS[k]>=0.02*N).sort((a,b)=>kdS[b]-kdS[a]).slice(0,8), ids=K.map(k=>kdId[k]); for(const P of askPic) if(!ids.includes(P.id)){ P.id=0; P.k=-1; P.c=P.p=null; P.l=[]; P.v=false; } for(const k of K){ let P=askPic.find(x=>x.id===kdId[k]); if(!P){ P=askPic.find(x=>x.id===0); if(!P)continue; P.id=kdId[k]; P.at=-1; } P.k=k; P.s=kdS[k]; } }
function askDraw(){ if(!ASK_ON)return; if(ASK_KIN){ if(askPic===null)askPic=Array.from({length:8},()=>({c:null,p:null,at:-1,r:0,id:0,k:-1,s:0,l:[]})); if(askPicAt<0||tick-askPicAt>=100||tick<askPicAt){ askPicAt=tick; askSlots(); } for(let g=0;g<8;g++) if(askPic[g].id>0)askDrawG(g); return; } if(askPic===null)askPic=askEach(()=>({c:null,p:null,at:-1,r:0}));""")
r("aRg[i]===G&&(b<0||aSum[i]>aSum[b]))b=i;","(ASK_KIN?aKd[i]===P.k:aRg[i]===G)&&(b<0||aSum[i]>aSum[b]))b=i;")
r("const Rw=Math.min(W,H)*0.2;","const Rw=ASK_KIN?Math.min(Math.min(W,H)*0.2,Math.max(W,H)/8.6)*Math.max(0.5,Math.min(1,Math.sqrt(4*P.s/Math.max(1,N)))):Math.min(W,H)*0.2;")
r("askAt[G].has((B[j].a[q]>>>0)","askAt[ASK_RG>1?G:0].has((B[j].a[q]>>>0)"); r("B=G*ASK_M;\n","B=ASK_RG>1?G*ASK_M:0;\n"); r("askAt[G].get(ks[kq++])","askAt[ASK_RG>1?G:0].get(ks[kq++])")
r("const m=Math.min(W,H)*0.015; X.drawImage(P.c,","const m=Math.min(W,H)*0.015; if(ASK_KIN){ const wide=W>=H, y=(G>>1)+0.5, a=(wide?W:H*0.94)/4*y, far=(G&1)===1, w=P.c.width; if(wide)X.drawImage(P.c,a-w/2,far?H-w-H*0.06:H*0.1); else X.drawImage(P.c,far?W-w-m:m,H*0.03+a-w/2); } else X.drawImage(P.c,")
r("function askCopies(k,m){ ","function askCopies(k,m){ kdAt=-1; ")
if len(sys.argv)>3:   # B: the knobs as defaults
    for k,x,y,n in [('TASK_ASKRG','4','1',2),('TASK_ASKKIN','0','1',1),('TASK_ASKKG','24','2',1),('TASK_ASKLIST','524256','2097120',1),('TASK_ASKOPEN','4096','16384',1),('TASK_ASKTRIES','1600','6400',1),('TASK_ASKPOOL','64','256',1)]: r("'__%s',%s)"%(k,x),"'__%s',%s)"%(k,y),n)
open(sys.argv[2],'w').write(s)
