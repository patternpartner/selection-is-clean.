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
r("ASK_NMAX=Math.max(8,Math.min(16,__tk('__TASK_ASKNMAX',16)|0))","ASK_NMAX=Math.max(8,Math.min(200,__tk('__TASK_ASKNMAX',200)|0))")
r("let askNI=8, askOW=8;","let askNI=8;")
r(" let aReg=new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))), aIn=askInputs(), aTmp=new Uint32Array(8), askGw=new Uint32Array(8), askBw=new Uint32Array(8), askHi=0;"," let aReg=null, aIn=null, askHi=0;")
fn('askInputs','')
cut("/* #734: FOUR WORDS AT A TIME.","/* the state of the registers as one number","""/* #744: A FUNCTION IS A SHARED DIAGRAM, NOT A TABLE. A table doubles with every input, so sixteen inputs were the end and a set of registers was 128 KB. A word is now the number of a node: the function of the inputs it needs, drawn as a tree of either-ors in which every part that is said twice is kept once, so two functions are the same function when their
   numbers are the same, and one that reads the fortieth input costs what it says and not what it could say. The functions of the first eight inputs are the leaves (256 bits each). An edge is a node's number times two, plus one for the opposite. Written in C (lab/port/out-744/dd.c, cc.sh) and carried here as WebAssembly; tables and SIMD are gone.
   R the registers, I the inputs, O the instructions run is to do, KA and KB the keys of what it showed. A key is worked out from the diagram, the same in every run. Nodes nobody holds are swept away by askGc */
const ASK_WASM='%s';
let askX=null, askPr=null, askOb=null, askKA=null, askKB=null, askK2=null, askLf=null, askLfAt=0, askGcAt=0, askOut=null, askSrc=null, askGcN=0, askLive=0; const ASK_GCN=1<<17, ASK_NL=__tk('__TASK_ASKNODES',21)|0, ASK_SIZE=__tk('__TASK_ASKSIZE',1000)|0;   /* TASK_ASKSIZE: a word that takes more nodes than this to draw is lost (any function of sixteen inputs takes at most 511) */
let askWm=null, askBase=0, askCap=0;
function askMem(){ const b=atob(ASK_WASM), u=new Uint8Array(b.length); for(let q=0;q<b.length;q++)u[q]=b.charCodeAt(q); const np=ASK_POOL*(ASK_TAIL+ASK_REG); askWm=new WebAssembly.Memory({initial:4+Math.ceil((2**19*4+2**16*16+np*4+65536)/65536)}); askX=new WebAssembly.Instance(new WebAssembly.Module(u),{env:{memory:askWm},e:{g:x=>taskSz5(x|0)}}).exports;
  askLfAt=askX.setup((askX.__heap_base.value+63)&~63,19,16); askBase=(askLfAt+32+np*4+63)&~63; askX.regs(ASK_REG); askX.limit(ASK_SIZE); askRoom(ASK_GCN);
  askWord(()=>0); aReg.fill(2); askR0=new Uint32Array(ASK_REG).fill(2); askInputs(0); }
/* room for n nodes before the next sweep, and a quarter more for the operation that crosses the line; the memory only ever grows, up to 2**TASK_ASKNODES nodes of 64 bytes */
function askRoom(n){ const X=askX, c=Math.min(2**ASK_NL,Math.ceil(n*1.25)); if(c>askCap){ const more=Math.ceil((askBase+c*64-askWm.buffer.byteLength)/65536); if(more>0)askWm.grow(more); askCap=c; X.room(askBase,c); const B=askWm.buffer, at=(g,m)=>new Uint32Array(B,g.value,m); aReg=at(X.R,ASK_REG); aIn=at(X.I,256); askKA=new Int32Array(B,X.KA.value,1024); askKB=new Int32Array(B,X.KB.value,1024); askK2=at(X.K2,2); askOb=new Uint16Array(B,X.O.value,1024); askLf=new Uint32Array(B,askLfAt,8); askPr=new Uint32Array(B,askLfAt+32,ASK_POOL*(ASK_TAIL+ASK_REG)); askRx=null; } askGcAt=Math.min(n,askCap*0.8); }
function askWord(f){ const t=new Uint32Array(8); for(let y=0;y<8;y++)t[y]=f(y); askLf.set(t); return askX.leaf(askLf.byteOffset); }   /* the function of inputs 0 to 7 with this table */
function askInputs(f){ for(let v=f;v<askNI;v++)aIn[v]=v<5?askWord(()=>[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]):v<8?askWord(y=>(y>>(v-5))&1?0xFFFFFFFF:0):askX.mk(v-7,2,3); }
/* every block anybody living stands on, once each (askThin walks them the same way) */
function askBlocks(f){ const P=new Set(), Z=new Set(), see=(B,j,n)=>{ for(;j<n;j++){ const z=B[j]; if(!Z.has(z)){ Z.add(z); f(z); } } }, one=p=>{ if(p===null||p===undefined||p.b===undefined||P.has(p))return; P.add(p); let j=0; for(let k=p.k;k!==null;k=k.up){ if(P.has(k))continue; P.add(k); see(k.B,k.up===null?0:k.up.j,k.j); } if(p.k!==null)j=p.k.j; see(p.b,j,p.b.length); }; for(const p of aProg)one(p); for(const p of askSeed)one(p); one(ASK_F0); for(const B of [askOut,askSrc]) if(B!==null)see(B,0,B.length); for(const L of askIn.values())see(L,0,L.length); }
const askHold=[];   /* functions held elsewhere: lists of edges (the drawing's) */
function askGc(e){ const X=askX, st=askX.stamp(), all=a=>{ if(a!==null&&a!==undefined)for(let q=0;q<a.length;q++)X.mark(a[q],st); }; all(aReg); all(askR0); all(askRx); all(e); for(let v=0;v<askNI;v++)X.mark(aIn[v],st); for(let q=0, n=askPc*(ASK_TAIL+ASK_REG);q<n;q++)X.mark(askPr[q],st); askBlocks(z=>{ all(z.e); all(z.x); }); for(const a of askHold)all(a); X.sweep(st); askLive=X.count(); askGcN++; askRoom(Math.max(ASK_GCN,2*askLive)); }
function askRun(o){ const n=o.length; if(n>1024){ let m=0; for(let f=0;f<n;f+=1024)m=askRun(o.subarray(f,f+1024)); return m; } askOb.set(o); return askX.run(n,askNI); }
function askNoise(m){ return m<=16?askZN[m]:61004*2**(m-16); }   /* a coin flip's grade for m inputs: it doubles with each */
"""%B64)
fn('askState',"function askState(){ askX.state(); return askK2[0]*2097152+(askK2[1]>>>11); }")
cut("function askWho(w)","function aKey(","")
fn('aKey',"function aKey(e){ askX.keyof(e); return askK2[0]*2097152+(askK2[1]>>>11); }")
r(" let askR0=new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))), askS0=0,"," let askR0=null, askS0=0,")
r("askKa=new Int32Array(ASK_BL+8), askKb=new Int32Array(ASK_BL+8), ","")
fn('askBlock',"""function askBlock(o,e,i,end,go){ if(askX.count()>askGcAt)askGc(e); const r=aReg; if(go!==true&&(e!==askRx||r!==askRr))r.set(e); const n=askRun(o);
  askRx=end?null:r.slice(); askRr=r; return {o,e,x:askRx,i,j:askState(),a:askKA.slice(0,n),b:askKB.slice(0,n),v:0,h:null}; }""")
fn('askGo',"function askGo(B,k,f,e){ if(k===f)return e; if(askX.count()>askGcAt)askGc(e); askRx=null; aReg.set(e); for(;k<f;k++)askRun(B[k].o); askRx=aReg.slice(); askRr=aReg; return askRx; }")
r("askF=f; const out=B.slice(0,f);","askF=f; const out=B.slice(0,f); askOut=out; askSrc=B;")
r("const askEvery=()=>askOW>=512?31:7;   /* of a circuit's blocks one in this many (and one) keeps its registers: 128 KB each at sixteen inputs */","const askEvery=()=>ASK_EVB, ASK_EVB=__tk('__TASK_ASKEVB',7)|0;   /* of a circuit's blocks one in this many (and one) keeps its registers */")
r("function askChunk(P){ const p=P.raw, out=[], M=askEvery();","function askChunk(P){ const p=P.raw, out=[], M=askEvery(); askOut=out;")
i=s.index("function askWide(n,load){"); 
fn('askWide',"""function askWide(n,load){ const o=askNI; if(n<=o)return; const fix=a=>{ const b=a.slice(); for(let q=0;q<b.length;q++) if((b[q]&15)===0)b[q]=n>16?(b[q]&0xF0)|((o>16?b[q]>>8:(b[q]>>8)&15)%o)<<8:(b[q]&~0xF00)|(((b[q]>>8)&15)%o)<<8; return b; }, Z=new Map(), P=new Set([ASK_F0]);
  for(const p of aProg)if(p!==null)P.add(p); for(const p of askSeed)if(p!==null)P.add(p); askNI=n; askInputs(o); for(const p of P){ p.k=null; if(p.b===undefined){ if(!load)p.raw=fix(p.raw); continue; } p.b=p.b.map(z=>{ let y=Z.get(z); if(y===undefined)Z.set(z,y={o:fix(z.o),e:z.e,x:z.x,i:z.i,j:z.j,a:z.a,b:z.b,v:z.v,h:z.h}); return y; }); }
  askRx=null; askPc=0; askIn=new Map(); askInN=0; if(askInit)askBare(); }   /* past sixteen an IN names its input with eight bits, not four */""")
r("Math.round(z*askZN[8]/askZN[m])","Math.round(z*askZN[8]/askNoise(m))")
r("let askLim=Infinity, askRun=0, aP=0, aQ=0; function askTwo(a,b,A,B){ return a<0&&b<0?(a===-1?0:1):a===-1?b+4:b===-1?a+5:a===-2?1+B:b===-2?2+A:a+b+4; }","")
cut("/* the least of a table's 2^m places","const ASK_NZ=","")
fn('askGrade',"function askGrade(e){ askM=0; const z=askX.grade(e); if(z>0)askM=askX.inputs(e,askX.stamp()); return z; }")
r("/* the grade of the table w; how many inputs it needs is left in askM */","/* the grade of a function; how many inputs it needs is left in askM */")
fn('askHard',"function askHard(){ const z=askGrade(aTmp); return z<1||(askM>4&&ASK_NZ*z>=askNoise(askM))?-1:z; } let aTmp=0;")
r("let askPr=new Uint32Array(ASK_ON?ASK_POOL*(ASK_TAIL+ASK_REG)*8:0), askPc=0;","let askPc=0;")
r("const r=aReg, W=askOW, Q=new Uint16Array(ASK_REG);","if(askX.count()>askGcAt)askGc(null); askPr.fill(2); let r=aReg; const W=1, Q=new Uint16Array(ASK_REG);")
r("{ const e=askAtB(B,k); askRx=null; r.set(e); }","{ const e=askAtB(B,k); askRx=null; r=aReg; r.set(e); }")
fn('askStep',"function askStep(x){ askRx=null; askOb[0]=x; return askX.run(1,askNI); }")
r("{ const a=askPq[o+u]*W, b=askPq[o+w]*W; if(askX!==null&&W>=32)askX.n(4*askTo,4*(askPo+a),4*(askPo+b),4*W); else for(let k=0;k<W;k++)aTmp[k]=~(askPr[a+k]&askPr[b+k]); } const y=aKey(aTmp,0,W);","aTmp=askX.nand(askPr[askPq[o+u]],askPr[askPq[o+w]]); const y=aKey(aTmp);")
r("bz=h; askBw.set(aTmp); askBk=y;","bz=h; askBk=y;")
r("function askNear(g){ let bz=0; if(askPc===0)return 0; const W=askOW;","function askNear(g){ let bz=0; if(askPc===0)return 0;")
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
# the drawing, for now: the seed head (askWeave wants tables)
if 'function askWeave' in s: fn('askWeave',"function askWeave(P,p,G,R){ return false; }")
r("const ASK_LQ=","if(ASK_ON)askMem(); const ASK_LQ=")
open(sys.argv[2],'w').write(s)
left=[w for w in ('askOW','askGw','askBw','askLeast','askSums','askL0','askMv(','askNand(','askAll','askTo','askSIMD','ASK_SIMD','askMod') if re.search(re.escape(w)+(r'\b' if w[-1]!='(' else ''),s)]; print('left over:',left)
