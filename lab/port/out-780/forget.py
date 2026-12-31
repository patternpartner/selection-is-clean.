#!/usr/bin/env python3
# #780: #769's forgetting on the engine after #775 (one anchor moved).
# #769: A CIRCUIT FORGETS ITS BEGINNING.  python3 forget.py in.html out.html    TASK_ASKKEEP=n: when the longest circuit has more than n instructions, every circuit drops its first blocks (as many pieces of 64 blocks each, so relatives still read alike)
# and starts from the words it held there. What was built since stays as it was; the skills only the first part showed are given up, and asks nobody meets any more leave the list, still known. 0: never (the world before, byte for byte)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("class askBl{ constructor(c,n){ this.c=c; this.length=n; }","class askBl{ constructor(c,n,st){ this.c=c; this.length=n; this.st=st; }")
r("if(p.length>0)c.push(p); return new askBl(c,n); }","if(p.length>0)c.push(p); return new askBl(c,n,this.st); }")
r("return new askBl(this.c.map(p=>p.map(f)),this.length); }","return new askBl(this.c.map(p=>p.map(f)),this.length,this.st); }")
r("const askBl0=new askBl([],0);","""/* #769: where a circuit starts: the sixteen words it held when it forgot what came before (e) and their number (i). A circuit that has forgotten nothing starts from bare registers. One object a start, however many have it */
askL.set(askL0); /* the constants of a long word's key: askMem puts them there, but a save's starts are read before any input opens */ const askSt0={e:askR0,i:askS0}, askSts=new Map(); function askSt(e,i){ let t=askSts.get(i); if(t===undefined)askSts.set(i,t={e,i}); return t; } const askBl0=new askBl([],0,askSt0);""")
r("if(k===0)return askGo(B,0,f,askR0);","if(k===0)return askGo(B,0,f,B.st.e);")
r("let i=f>0?B.at(f-1).j:askS0, live=false, c=0","let i=f>0?B.at(f-1).j:B.st.i, live=false, c=0")   # after #775
r("function askChunk(P){ const p=P.raw, out=[], M=askEvery(); let i=askS0, live=false;","function askChunk(P){ const p=P.raw, out=[], M=askEvery(), st=P.st||askSt0; out.st=st; let i=st.i, live=false;")
r("P.raw=null; return P.b=askBl0.pre(0,out); }","P.raw=null; return P.b=(st===askSt0?askBl0:new askBl([],0,st)).pre(0,out); }")
r("function askMk(a){ return {length:a.length,b:undefined,raw:a,k:null,u:null,f:0}; }","function askMk(a){ return {length:a.length,b:undefined,raw:a,k:null,u:null,f:0,st:null}; }")
r("P=new Set(), see=(B,j,n)=>","P=new Set(), T=new Set(), see=(B,j,n)=>")
r("P.add(p); const B=p.b, n=B.length; let j=0;","P.add(p); const B=p.b, n=B.length; T.add(B.st); let j=0;")
r("nm(askR0); for(const z of K)if(z.e!==null)nm(z.e); }","nm(askR0); askSts.clear(); for(const t of T) if(t!==askSt0){ nm(t.e); askSts.set(t.i,t); } for(const z of K)if(z.e!==null)nm(z.e); }")
r("if(a===b)return 0; let i=askSkip(A,B)","if(a===b)return 0; if(A.st!==B.st)return A.st.i-B.st.i; let i=askSkip(A,B)")
r("askMg[0]++; let f=askSkip(A,B);","askMg[0]++; if(A.st!==B.st){ askMg[1]++; return p; } let f=askSkip(A,B);")
# saving: a table of the words, a start as sixteen of them and its number, and for each circuit of the table which start it has
r("const RK=askRank(row); for(let q=0;q<ky.length;q++) if(on[q]){","const RK=askRank(row), wd=new Map(), sw=[], ss=[], sx=new Map(), sr=row.map(p=>{ const t=p.b.st; if(t===askSt0)return 0; let x=sx.get(t); if(x===undefined){ ss.push([t.i].concat(t.e.map(n=>{ let y=wd.get(n); if(y===undefined){ wd.set(n,y=sw.length); sw.push(askB64(n.w)); } return y; }))); sx.set(t,x=ss.length); } return x; }); for(let q=0;q<ky.length;q++) if(on[q]){")
r("if(ASK_RG>1)o.cut=askCut;","if(ss.length>0)o.st={w:sw,s:ss,r:sr}; if(ASK_RG>1)o.cut=askCut;")
r("function askOpen(A){ if(A.d===undefined&&askLazy(A))","function askOpen(A){ if(A.d!==undefined)return A.d; const d=askOpen1(A); if(A.st){ const W=A.st.w.map(t=>{ const w=askU(t,Uint32Array), k=aKey(w,0,w.length), g=k%2097152, n=askNm.get(k); if(n!==undefined)return n; const m={h:((k-g)/2097152)|0,g,w}; askNm.set(k,m); return m; }), S=A.st.s.map(x=>askSt(x.slice(1).map(q=>W[q]),x[0])); A.st.r.forEach((x,q)=>{ if(x>0&&d[q])d[q].st=S[x-1]; }); } return d; }\nfunction askOpen1(A){ if(A.d===undefined&&askLazy(A))")
# what was mastered once and has left the list: two generations of a million keys, the older one let go when the newer is full
r("askKnown=askEach(()=>new Set()); let askKy","askKnown=askEach(()=>new AskOld()); let askKy")
r("const ASK_MM=ASK_ON?ASK_M*ASK_RG","class AskOld{ constructor(){ this.clear(); } clear(){ this.a=new Set(); this.b=new Set(); this.s=new Set(); } has(y){ return this.a.has(y)||this.b.has(y)||this.s.has(y); } add(y){ if(this.has(y))return; if(this.a.size>=1048576){ this.b=this.a; this.a=new Set(); } this.a.add(y); } delete(y){ this.a.delete(y); this.b.delete(y); } forEach(f){ this.b.forEach(f); this.a.forEach(f); } get size(){ return this.a.size+this.b.size; } }   /* #769: keys that are not to be asked for: s the bare inputs, a and b two generations of what was mastered once and has left the list */\nconst ASK_MM=ASK_ON?ASK_M*ASK_RG")
r("for(let v=0;v<askNI;v++)kn.add(aKey(aIn,v*askOW,askOW));","for(let v=0;v<askNI;v++)kn.s.add(aKey(aIn,v*askOW,askOW));")
# forgetting
r("function askGrow(){","""const ASK_KEEP=Math.max(0,__tk('__TASK_ASKKEEP',400000)|0); let askSweep=false, askPcs=0;
function askForgetOld(){ let P=null; for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&(P===null||aProg[i].length>P.length))P=aProg[i]; if(P===null||P.length<=ASK_KEEP)return; if(P.b===undefined)askChunk(P); let d=0, l=P.length; for(const C=P.b.c;d<C.length-2&&l>ASK_KEEP*.8;d++)for(const z of C[d])l-=z.o.length; if(d===0)return;
  const Z=new Map(), cut=p=>{ if(p===null)return null; let q=Z.get(p); if(q!==undefined)return q; const B=p.b===undefined?askChunk(p):p.b; q=p; if(B.c.length>d+1){ let n=0; for(let k=0;k<d;k++)for(const z of B.c[k])n+=z.o.length; const e=askAtB(B,d*64); q={length:p.length-n,b:new askBl(B.c.slice(d),B.length-d*64,askSt(e,B.at(d*64-1).j)),raw:null,k:null,u:null,f:0,st:null}; } Z.set(p,q); return q; };
  for(let i=0;i<N;i++)aProg[i]=palive[i]?cut(aProg[i]):null; for(let g=0;g<ASK_RG;g++)askSeed[g]=cut(askSeed[g]); askTab=null; for(let i=0;i<N;i++) if(palive[i])askEval(i); askSweep=true; askPcs+=d; tEv.aCut=(tEv.aCut|0)+1; }
function askSwept(B,E,c,g){ let n=0; for(let k=0;k<E;k++) if(askOn[B+k]&&askMast[B+k]!==0&&c[k]===0){ const y=askKy[B+k]; askGoneN.push(k); askOn[B+k]=0; askMast[B+k]=0; if(k<askLow[g])askLow[g]=k; askAt[g].delete(y); askKnown[g].add(y); n++; } if(n>0)askDirty[g]=true; tEv.aGone=(tEv.aGone|0)+n; }
function askGrow(){""")
r("  askLook++; let H=0, L=0, S=0, D=0,","  if(ASK_KEEP>0)askForgetOld(); tEv.aKeep=ASK_KEEP; askLook++; const sweep=askSweep; askSweep=false; let H=0, L=0, S=0, D=0,")
r("askCount(near,c,shw?null:W);","askCount(near,c,shw||sweep?null:W);")
r("askFull=false; askClean=!askDirty[g];","askFull=false; if(sweep)askSwept(Bk,E,c,g); askClean=!askDirty[g];")
r("askGoneC.length=askGoneZ.length=0; for(let qf=0;","askGoneC.length=askGoneZ.length=0; if(sweep)made=true; for(let qf=0;")
open(sys.argv[2],'w').write(s)
