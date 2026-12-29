#!/usr/bin/env python3
# #744: the circuits' words become shared decision diagrams.  bash cc.sh dd.wasm; python3 dd.py engine-in.html engine-out.html dd.wasm
import sys,base64,re
s=open(sys.argv[1]).read(); B64=base64.b64encode(open(sys.argv[3],'rb').read()).decode()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
def fn(name,new):   # one whole function by its name
    global s; h='function '+name+'('; assert s.count(h)==1,(name,s.count(h)); i=s.index(h); k=s.index('{',s.index(')',i)); d=0; q=k
    while True:
        c=s[q]
        if c in '\'"': 
            e=q+1
            while s[e]!=c: e+=2 if s[e]=='\\' else 1
            q=e
        elif c=='{': d+=1
        elif c=='}':
            d-=1
            if d==0: break
        q+=1
    s=s[:i]+new+s[q+1:]
def line(start,new):   # a whole line by how it starts
    global s; assert s.count('\n'+start)==1,(s.count('\n'+start),start[:90]); i=s.index('\n'+start)+1; j=s.index('\n',i); s=s[:i]+new+s[j:]
def cut(a,b,new):      # from a up to b
    global s; assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
r("ASK_NMAX=Math.max(8,Math.min(16,__tk('__TASK_ASKNMAX',16)|0))","ASK_NMAX=Math.max(8,Math.min(200,__tk('__TASK_ASKNMAX',16)|0))")
r("let askNI=8, askOW=8;","let askNI=8;")
r(" let aReg=new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))), aIn=askInputs(), aTmp=new Uint32Array(8), askGw=new Uint32Array(8), askBw=new Uint32Array(8), askHi=0;"," let aReg=null, aIn=null, askHi=0;")
fn('askInputs','')
cut("/* #734: FOUR WORDS AT A TIME.","/* the state of the registers as one number","""/* #744: A FUNCTION IS A SHARED DIAGRAM, NOT A TABLE. A table doubles with every input, so sixteen inputs were the end and a set of registers was 128 KB. A word is now the number of a node: the function of the inputs it needs, drawn as a tree of either-ors in which every part that is said twice is kept once, so two functions are the same function when their
   numbers are the same, and one that reads the fortieth input costs what it says and not what it could say. The functions of the first eight inputs are the leaves (256 bits each). An edge is a node's number times two, plus one for the opposite. Written in C (lab/port/out-744/dd.c, cc.sh) and carried here as WebAssembly; tables and SIMD are gone.
   R the registers, I the inputs, O the instructions run is to do, KA and KB the keys of what it showed. A key is worked out from the diagram, the same in every run. Nodes nobody holds are swept away by askGc */
const ASK_WASM='%s';
let askX=null, askPr=null, askOb=null, askKA=null, askKB=null, askK2=null, askSh=null, askLf=null, askLfAt=0, askGcAt=0, askOut=null, askSrc=null, askGm=0, askGcN=0, askLive=0; const ASK_GCN=1<<17, ASK_NL=__tk('__TASK_ASKNODES',21)|0, ASK_SIZE=__tk('__TASK_ASKSIZE',511)|0, ASK_SIZW=__tk('__TASK_ASKSIZW',128)|0;   /* TASK_ASKSIZE: a word that takes more nodes than this to draw is lost (any function of sixteen inputs takes at most 511), and more than TASK_ASKSIZW when it needs more than sixteen inputs */
let askWm=null, askBase=0, askCap=0;
function askMem(){ const b=atob(ASK_WASM), u=new Uint8Array(b.length); for(let q=0;q<b.length;q++)u[q]=b.charCodeAt(q); const np=ASK_POOL*(ASK_TAIL+ASK_REG); askWm=new WebAssembly.Memory({initial:4+(__tk('__TASK_ASKXTRA',0)|0)+Math.ceil((2**19*4+2**16*16+np*4+65536)/65536)}); askX=new WebAssembly.Instance(new WebAssembly.Module(u),{env:{memory:askWm},e:{g:x=>taskSz5(x|0)}}).exports;
  askLfAt=askX.setup((askX.__heap_base.value+63)&~63,19,16); askBase=(askLfAt+32+np*4+63)&~63; askX.regs(ASK_REG); askLimit(); askRoom(ASK_GCN);
  askWord(()=>0); aReg.fill(2); askR0=new Uint32Array(ASK_REG).fill(2); askInputs(0); }
/* room for n nodes before the next sweep, and 2**18 more for the operation that crosses the line; the memory only ever grows, up to 2**TASK_ASKNODES nodes of 64 bytes */
function askRoom(n){ const X=askX, c=Math.min(2**ASK_NL,n+2**18); if(c>askCap){ const more=Math.ceil((askBase+c*64-askWm.buffer.byteLength)/65536); if(more>0)askWm.grow(more); askCap=c; X.room(askBase,c); const B=askWm.buffer, at=(g,m)=>new Uint32Array(B,g.value,m); aReg=at(X.R,ASK_REG); aIn=at(X.I,256); askKA=new Int32Array(B,X.KA.value,1024); askKB=new Int32Array(B,X.KB.value,1024); askK2=at(X.K2,2); askSh=at(X.shown,1); askOb=new Uint16Array(B,X.O.value,1024); askLf=new Uint32Array(B,askLfAt,8); askPr=new Uint32Array(B,askLfAt+32,ASK_POOL*(ASK_TAIL+ASK_REG)); askRx=null; } askGcAt=Math.min(n,askCap-2**18); X.sweepat(askGcAt); }
function askLimit(){ if(askNI<=16)askX.limit(1023,1023); else askX.limit(ASK_SIZE,Math.min(ASK_SIZE,ASK_SIZW)); }   /* up to sixteen inputs nothing can be too big, and nothing is counted */
function askWord(f){ const t=new Uint32Array(8); for(let y=0;y<8;y++)t[y]=f(y); askLf.set(t); return askX.leaf(askLf.byteOffset); }   /* the function of inputs 0 to 7 with this table */
function askInputs(f){ for(let v=f;v<askNI;v++)aIn[v]=v<5?askWord(()=>[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]):v<8?askWord(y=>(y>>(v-5))&1?0xFFFFFFFF:0):askX.mk(v-7,2,3); }
/* every block anybody living stands on, once each (askThin walks them the same way) */
function askBlocks(f){ const P=new Set(), G=++askGm, see=(B,j,n)=>{ for(;j<n;j++){ const z=B[j]; if(z.m!==G){ z.m=G; f(z); } } }, one=p=>{ if(p===null||p===undefined||p.b===undefined||P.has(p))return; P.add(p); let j=0; for(let k=p.k;k!==null;k=k.up){ if(P.has(k))continue; P.add(k); see(k.B,k.up===null?0:k.up.j,k.j); } if(p.k!==null)j=p.k.j; see(p.b,j,p.b.length); }; for(const p of aProg)one(p); for(const p of askSeed)one(p); one(ASK_F0); for(const B of [askOut,askSrc]) if(B!==null)see(B,0,B.length); for(const L of askIn.values())see(L,0,L.length); }
const askHold=[];   /* functions held elsewhere: lists of edges (the drawing's) */
function askGc(e){ const X=askX, st=askX.stamp(), all=a=>{ if(a!==null&&a!==undefined)for(let q=0;q<a.length;q++)X.mark(a[q],st); }; all(aReg); all(askR0); all(askRx); all(e); all(askE); for(let v=0;v<askNI;v++)X.mark(aIn[v],st); for(let q=0, n=Math.min(askPr.length,(askPc+1)*(ASK_TAIL+ASK_REG));q<n;q++)X.mark(askPr[q],st); askBlocks(z=>{ if(z.e!==null)all(z.e); if(z.x!==null&&z.x!==z.e)all(z.x); }); for(const a of askHold)all(a); X.sweep(st); askLive=X.count(); askGcN++; askRoom(Math.max(ASK_GCN,2*askLive)); }
/* the instructions o on the registers aReg; how many functions were shown (their keys in askKA and askKB). A sweep may fall between any two instructions: what a caller still wants must be in a register, a block of the living, askOut, askSrc, askE or askHold */
let askE=null; function askRun(o){ const n=o.length; if(n>1024){ let m=0; for(let f=0;f<n;f+=1024)m=askRun(o.subarray(f,f+1024)); return m; } askOb.set(o); for(let q=0;(q=askX.run(q,n,askNI))<n;)askGc(null); return askSh[0]; }
function askNoise(m){ return m<=16?askZN[m]:61004*2**(m-16); }   /* a coin flip's grade for m inputs: it doubles with each */
"""%B64)
fn('askState',"function askState(){ askX.state(); return askK2[0]*2097152+(askK2[1]>>>11); }")
cut("function askWho(w)","function aKey(","")
fn('aKey',"function aKey(e){ askX.keyof(e); return askK2[0]*2097152+(askK2[1]>>>11); }")
r(" let askR0=new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))), askS0=0,"," let askR0=null, askS0=0,")
r("askKa=new Int32Array(ASK_BL+8), askKb=new Int32Array(ASK_BL+8), ","")
fn('askBlock',"""function askBlock(o,e,i,end,go){ if(go!==true&&(e!==askRx||aReg!==askRr))aReg.set(e); askE=e; const n=askRun(o), r=aReg;
  askRx=end?null:r.slice(); askRr=r; return {o,e,x:askRx,i,j:askState(),a:askKA.slice(0,n),b:askKB.slice(0,n),v:0,h:null,m:0}; }""")
fn('askGo',"function askGo(B,k,f,e){ if(k===f)return e; askRx=null; aReg.set(e); for(;k<f;k++)askRun(B[k].o); askRx=aReg.slice(); askRr=aReg; return askRx; }")
r("askF=f; const out=B.slice(0,f);","askF=f; const out=B.slice(0,f); askOut=out; askSrc=B;")
r("const askEvery=()=>askOW>=512?31:7;   /* of a circuit's blocks one in this many (and one) keeps its registers: 128 KB each at sixteen inputs */","const askEvery=()=>ASK_EVB, ASK_EVB=__tk('__TASK_ASKEVB',7)|0;   /* of a circuit's blocks one in this many (and one) keeps its registers */")
r("function askChunk(P){ const p=P.raw, out=[], M=askEvery();","function askChunk(P){ const p=P.raw, out=[], M=askEvery(); askOut=out;")
i=s.index("function askWide(n,load){"); 
fn('askWide',"""function askWide(n,load){ const o=askNI; if(n<=o)return; const fix=a=>{ const b=a.slice(); for(let q=0;q<b.length;q++) if((b[q]&15)===0)b[q]=n>16?(b[q]&0xF0)|((o>16?b[q]>>8:(b[q]>>8)&15)%o)<<8:(b[q]&~0xF00)|(((b[q]>>8)&15)%o)<<8; return b; }, Z=new Map(), P=new Set([ASK_F0]);
  for(const p of aProg)if(p!==null)P.add(p); for(const p of askSeed)if(p!==null)P.add(p); askNI=n; askInputs(o); askLimit(); for(const p of P){ p.k=null; if(p.b===undefined){ if(!load)p.raw=fix(p.raw); continue; } p.b=p.b.map(z=>{ let y=Z.get(z); if(y===undefined)Z.set(z,y={o:fix(z.o),e:z.e,x:z.x,i:z.i,j:z.j,a:z.a,b:z.b,v:z.v,h:z.h,m:0}); return y; }); }
  askRx=null; askPc=0; askIn=new Map(); askInN=0; if(askInit)askBare(); }   /* past sixteen an IN names its input with eight bits, not four */""")
r("Math.round(z*askZN[8]/askZN[m])","Math.round(z*askZN[8]/askNoise(m))")
r("let askLim=Infinity, askRun=0, aP=0, aQ=0; function askTwo(a,b,A,B){ return a<0&&b<0?(a===-1?0:1):a===-1?b+4:b===-1?a+5:a===-2?1+B:b===-2?2+A:a+b+4; }","")
cut("/* the least of a table's 2^m places","const ASK_NZ=","")
fn('askGrade',"function askGrade(e){ askM=0; const z=askX.grade(e); if(z>0)askM=askX.inputs(e,askX.stamp()); return z; }")
r("/* the grade of the table w; how many inputs it needs is left in askM */","/* the grade of a function; how many inputs it needs is left in askM */")
r("function askWorth(z,m){ return m>8","let askW4=0; function askWorth(z,m){ return ASK_PAYN===4?(askW4>0?askW4*askW4>>2:1):m>8")
r("ASK_PAYN>0?askWorth(gr,askBm):gr","ASK_PAYN===1?askWorth(gr,askBm):gr")   # with 2 and up gr is the worth already (it was scaled twice)
r("let h=askHard();","let h=askHard(bz);")
fn('askHard',"function askHard(bz){ const z=askGrade(aTmp); if(ASK_PAYN===4){ if(z<1||askX.seen()>ASK_ASZ||askM*askM>>2<=bz)return -1; const m0=askM, w=askX.strip(aTmp), y=askGrade(w), m=askM; askM=m0; if(y<1||(m>4&&ASK_NZ*y>=askNoise(m)))return -1; askW4=m; return y; } return z<1||(askM>4&&ASK_NZ*z>=askNoise(askM))||(ASK_ASZ>0&&askM>8&&askX.seen()>ASK_ASZ)?-1:z; } const ASK_ASZ=__tk('__TASK_ASKASZ',0)|0; let aTmp=0;")
r("let askPr=new Uint32Array(ASK_ON?ASK_POOL*(ASK_TAIL+ASK_REG)*8:0), askPc=0;","let askPc=0;")
r("const r=aReg, W=askOW, Q=new Uint16Array(ASK_REG);","if(askX.count()>askGcAt)askGc(null); askPr.fill(2); const W=1, Q=new Uint16Array(ASK_REG);")
r("{ const e=askAtB(B,k); askRx=null; r.set(e); }","{ const e=askAtB(B,k); askRx=null; aReg.set(e); }")
r("askPr.set(r.subarray(d*W,d*W+W),c*W);","askPr[c]=aReg[d];")
r("const k=askBlock(o,at(),i,f===L.length-1); out.push(k); e=k.x; i=k.j; } else { const m=f===L.length-1?o.length-48:o.length>>1, k=askBlock(o.slice(0,m),at(),i), l=askBlock(","const k=askBlock(o,at(),i,f===L.length-1); out.push(k); e=k.x; i=k.j; } else { const m=f===L.length-1?o.length-48:o.length>>1, k=askBlock(o.slice(0,m),at(),i); out.push(k); const l=askBlock(")
r("out.push(k,l); e=l.x;","out.push(l); e=l.x;")
fn('askStep',"function askStep(x){ askRx=null; askOb[0]=x; while(askX.run(0,1,askNI)<1)askGc(null); }")
r("{ const a=askPq[o+u]*W, b=askPq[o+w]*W; if(askX!==null&&W>=32)askX.n(4*askTo,4*(askPo+a),4*(askPo+b),4*W); else for(let k=0;k<W;k++)aTmp[k]=~(askPr[a+k]&askPr[b+k]); } const y=aKey(aTmp,0,W);","aTmp=askX.nand(askPr[askPq[o+u]],askPr[askPq[o+w]]); const y=aKey(aTmp);")
r("bz=h; askBw.set(aTmp); askBk=y;","bz=h; askBk=y;")
r("function askNear(g){ let bz=0; if(askPc===0)return 0; const W=askOW;","function askNear(g){ let bz=0; if(askPc===0)return 0; if(askX.count()>askGcAt)askGc(null);")
r("kn.add(aKey(aIn,v*askOW,askOW)); }","kn.add(aKey(aIn[v])); }")
r("bare.add(aKey(aIn,v*askOW,askOW));","bare.add(aKey(aIn[v]));")
r("const o={v:4,","const o={v:4,dd:1,")
# loading
r("if(!old&&A.ni>askNI)askWide(Math.min(16,A.ni|0),true);","if(!old&&A.ni>askNI)askWide(Math.min(255,A.ni|0),true);")
r("f=0; for(let q=0;q<ky.length;q++){ if(ky[q]>=2&&ky[q]-2>=RK.n)throw new Error('an ask nobody shows'); ky[q]=ky[q]===0?0:ky[q]===1?km[f++]:RK.key(ky[q]-2); } if(askSum(ky)!==A.ck)throw new Error('the asks of this save do not add up'); }","f=0; if(A.dd!==1)tr=askOld(A,km); for(let q=0;q<ky.length;q++){ if(ky[q]>=2&&ky[q]-2>=RK.n)throw new Error('an ask nobody shows'); ky[q]=ky[q]===0?0:ky[q]===1?(tr===null?km[f++]:tr.get(km[f++])||0):RK.key(ky[q]-2); } if(tr===null&&askSum(ky)!==A.ck)throw new Error('the asks of this save do not add up'); } else if(A.v===3){ tr=askOld(A,ky); for(let q=0;q<ky.length;q++)ky[q]=tr.get(ky[q])||0; }")
r("const old=A.v<3, rg=","let tr=null; const old=A.v<3, rg=")
r("askBare(); const W=new Uint32Array(askOW);","askBare();")
r("if(!A.on[q])continue; const G=","if(!A.on[q]||(!old&&ky[q]===0))continue; const G=")
r("if(old){ for(let x=0;x<askOW;x++)W[x]=w[q*8+x%8]; y=aKey(W,0,askOW); z=Math.max(1,askGrade(W)); s=askM; }","if(old){ const e=askWord(x=>w[q*8+x]); y=aKey(e); z=Math.max(1,askGrade(e)); s=askM; }")
r("const y=aKey(P,q,8);","const y=aKey(askWord(x=>P[q+x]));")
r("for(const y of askUnpack(s))askKnown[g].add(y); });","for(let y of askUnpack(s)){ if(tr!==null){ y=tr.get(y); if(y===undefined)continue; } askKnown[g].add(y); } });")
r("function askLoad(A){","""/* #744: a save from before the diagrams names functions by a key taken on their tables. Every function the living show is looked at once, both ways, and what nobody shows is forgotten (it may be asked for again) */
function askOld(A,want){ const T=new Map(), S=new Set(want), Z=new Set(), done=new Set(); for(const s of A.pk)for(const y of askUnpack(s))S.add(y); for(const p of new Set(askOpen(A))){ if(p===null)continue; if(p.b===undefined)askChunk(p); const B=p.b; let on=false; for(let k=0;k<B.length;k++){ const z=B[k]; if(Z.has(z)){ on=false; continue; } Z.add(z); if(!on){ const e=askAtB(B,k); aReg.set(e); askRx=null; on=true; } let q=0; for(const x of z.o){ if((x&15)===3){ const y=(z.a[q]>>>0)*2097152+z.b[q]; q++; if(!done.has(y)){ done.add(y); askX.oldkey(aReg[(x>>4)&ARM]); const u=askK2[0]*2097152+(askK2[1]>>>11); if(S.has(u))T.set(u,y); } } else askStep(x); } if(askX.count()>askGcAt)askGc(null); } } return T; }
function askLoad(A){""")
# the drawing walks the diagrams, a pixel at a time
fn('askWeave',"""function askWeave(P,p,G,R){ const z=Math.ceil(2*R); if(P.c===null)P.c=__artCanvas(z,z); const B=p.b; if(P.l===undefined){ P.l=[]; askHold.push(P.l); }
  const keep=Array.from(aReg); { let k=Math.max(0,B.length-4), wants=[]; for(let j=k;j<B.length;j++)for(let q=0;q<B[j].a.length;q++)wants.push(askAt[G].has((B[j].a[q]>>>0)*2097152+B[j].b[q])); const e=askAtB(B,k), outs=[]; askRx=null; aReg.set(e); askHold.push(keep,outs); let q=0;
    for(;k<B.length;k++)for(const x of B[k].o){ askStep(x); if((x&15)===3&&wants[q++]===true){ outs.push(aReg[(x>>4)&ARM]); if(outs.length>16)outs.shift(); } }
    for(let y=outs.length-1;y>=0&&P.l.length<3;y--) if(!P.l.includes(outs[y]))P.l.push(outs[y]); if(P.l.length===3) for(let y=outs.length-1;y>=0;y--) if(!P.l.includes(outs[y])){ P.l.pop(); P.l.unshift(outs[y]); break; } }
  askHold.length-=2; aReg.set(keep); askRx=null; if(P.l.length<3)return false; const M=new Uint32Array(askWm.buffer), at=askBase>>>2, rk=new Int8Array(264).fill(-1), says=(e,s)=>{ let c=e&1, o=at+(e>>>1)*16, v; while((v=M[o+7]&255)>0){ const r=rk[v+7], y=M[o+(r>=0&&((s>>>r)&1)?1:0)]; c^=y&1; o=at+(y>>>1)*16; } let i=0; for(let k=0;k<8;k++){ const r=rk[k]; if(r>=0&&((s>>>r)&1))i|=1<<k; } return ((M[o+8+(i>>5)]>>>(i&31))&1)^c; };   /* what the function e says in the case s: a bit for each input that counts, by its rank */
  /* which inputs it needs, and how much each matters to the three: how often turning it over turns the answer, in 512 cases always the same */
  const need=new Set(), seen=new Set(), go=k=>{ if(seen.has(k))return; seen.add(k); const o=at+k*16, v=M[o+7]&255; if(v>0){ need.add(v+7); go(M[o]>>>1); go(M[o+1]>>>1); } else for(let b=0;b<8;b++)need.add(b); }; for(const e of P.l)go(e>>>1); let by=[...need].sort((a,b)=>a-b).slice(-32), inf=by.map(()=>0); by.forEach((v,r)=>rk[v]=r); let h=1; for(let c=0;c<512;c++){ h=(Math.imul(h,1664525)+1013904223)|0; const s=h^(h>>>15); for(const e of P.l){ const y=says(e,s); for(let r=0;r<by.length;r++) if(says(e,s^(1<<r))!==y)inf[r]++; } }
  by=by.map((v,r)=>[v,inf[r]]).filter(a=>a[1]>0).sort((a,b)=>b[1]-a[1]||a[0]-b[0]).map(a=>a[0]); rk.fill(-1); by.forEach((v,r)=>rk[v]=r); const m=by.length; if(m<2)return false; const nu=(m+1)>>1, nv=m>>1, U=new Uint32Array(1<<nu), V=new Uint32Array(1<<nv); for(let u=0;u<U.length;u++){ const c=u^(u>>1); for(let y=0;y<nu;y++) if((c>>(nu-1-y))&1)U[u]|=1<<(2*y); } for(let v=0;v<V.length;v++){ const c=v^(v>>1); for(let y=0;y<nv;y++) if((c>>(nv-1-y))&1)V[v]|=1<<(2*y+1); }
  P.c.width=z; P.c.height=z; const g=P.c.getContext('2d'); if(!g||typeof g.createImageData!=='function')return false; const I=g.createImageData(z,z); if(!I||!I.data)return false; const D=I.data, ink=ASK_INK[G&3], F=Math.max(3,Math.min(8,(m+1)>>1)), [A,E,C]=P.l;
  for(let y=0,o=0;y<z;y++)for(let x=0;x<z;x++,o+=4){ let cr=0,cg=0,cb=0,h=0; for(let q=0;q<4;q++){ const X0=(x+0.25+0.5*(q&1)-R)/R, Y0=(y+0.25+0.5*(q>>1)-R)/R, d=Math.sqrt(X0*X0+Y0*Y0); if(d>=1)continue; h++; let a=(Math.atan2(X0,-Y0)/6.283185307+1)%1*F; a-=Math.floor(a); a=2*Math.min(a,1-a); const i=U[Math.min(U.length-1,(a*U.length)|0)]|V[(d*V.length)|0], c=ink[says(A,i)*4+says(E,i)*2+says(C,i)]; cr+=c[0]; cg+=c[1]; cb+=c[2]; }
    if(h>0){ D[o]=cr/h; D[o+1]=cg/h; D[o+2]=cb/h; D[o+3]=h*63.75; } }
  g.putImageData(I,0,0); P.v=true; return true; }""")
r("What a circuit has learnt is a function of up to sixteen inputs, and that is a yes or a no for each of 65,536 cases: 256 by 256 of them.","What a circuit has learnt is a function, a yes or a no for every case its inputs can make: of sixteen, 256 by 256 of them (#744: of as many as it needs; past 32 the ones that matter least are held at no).")
r("const ASK_LQ=","if(ASK_ON)askMem(); const ASK_LQ=")
open(sys.argv[2],'w').write(s)
left=[w for w in ('askOW','askGw','askBw','askLeast','askSums','askL0','askMv(','askNand(','askAll','askTo','askSIMD','ASK_SIMD','askMod') if re.search(re.escape(w)+(r'\b' if w[-1]!='(' else ''),s)]; print('left over:',left)
