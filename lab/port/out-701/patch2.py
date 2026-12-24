import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
def r(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
CODE=r'''/* #701: TASK_ASK=1 - A WORLD THAT ASKS. Everything a creature publishes is built from words it heard, so one small pump answers every task (#690), its ladder has a top (#699) and a night's gain is a climb to it (#700). Here each
   creature also INHERITS A CIRCUIT of its own (aProg: IN, NAND, COPY, OUT on four words; nobody else's words), run once at birth on the bare inputs. The world asks for particular functions; a creature's circuit does the asks it
   outputs. When a tenth of the living can do two things, the world asks for the two put together (NAND of two mastered functions; level = 1 + the higher level of its parts). Births are ranked by recent income x exp(ASK_B x the
   levels of the asks a creature does). It draws from its own generator, so ASK_B=0 is today's world with the circuits drifting beside it (the control). lab/port/bench/asks.c is the model. */
const TASK_ASK=TASK_OPEN?(__tk('__TASK_ASK',0)|0):0, ASK_ON=TASK_ASK!==0, ASK_B=__tk('__TASK_ASKB',30)/1000, ASK_M=512, ASK_EV=Math.max(10,__tk('__TASK_ASKEV',200)|0), ASK_CAP=1000, ASK_FW=16, ASK_MU=__tk('__TASK_ASKMU',8)/1000, ASK_INS=__tk('__TASK_ASKINS',200)/1000, ASK_DEL=__tk('__TASK_ASKDEL',100)/1000, ASK_DUP=__tk('__TASK_ASKDUP',50)/1000, aGen=new Uint16Array(ASK_ON?CAP:0);   /* aGen: births since the circuits began, along a creature's own line */
const aProg=ASK_ON?new Array(CAP).fill(null):null, aCan=new Uint32Array(ASK_ON?CAP*ASK_FW:0), aSum=new Float64Array(ASK_ON?CAP:0), aN=new Uint16Array(ASK_ON?CAP:0), aReg=new Uint32Array(32), aIn=new Uint32Array(64), aTmp=new Uint32Array(8);
const askW=new Uint32Array(ASK_M*8), askL=new Int16Array(ASK_M), askOn=new Uint8Array(ASK_M), askMast=new Int32Array(ASK_M), askAt=new Map(), askKnown=new Set(), askPW=[], askPL=[]; let askS=0, askN=0, askTop=0, askInit=false;
for(let v=0;v<8;v++)for(let x=0;x<8;x++)aIn[v*8+x]=v<5?[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]:((x>>(v-5))&1?0xFFFFFFFF:0);
const ASK_F0=Uint16Array.from([0|0<<4|0<<8, 0|1<<4|1<<8, 1|2<<4|0<<8|1<<12, 3|2<<4]);   /* the founder: IN a, IN b, NAND, OUT. An instruction is op | d<<4 | s<<8 | t<<12; ops 0 IN 1 NAND 2 COPY 3 OUT, 4 a blank */
function aR(){ askS=(askS+0x6D2B79F5)|0; let t=Math.imul(askS^(askS>>>15),1|askS); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; }
function aKey(w,o){ let h=2166136261, g=0x9E3779B9|0; for(let x=0;x<8;x++){ const v=w[o+x]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } return (h>>>0)*2097152+((g>>>0)>>>11); }
function askEval(i){ const p=aProg[i], b=i*ASK_FW; aCan.fill(0,b,b+ASK_FW); aSum[i]=0; aN[i]=0; if(p===null)return; const r=aReg; r.fill(0); let sum=0, n=0;
  for(let q=0;q<p.length;q++){ const x=p[q], op=x&15, d=((x>>4)&3)*8; if(op===1){ const s=((x>>8)&3)*8, t=((x>>12)&3)*8; for(let k=0;k<8;k++)r[d+k]=~(r[s+k]&r[t+k]); } else if(op===0){ const s=((x>>8)&7)*8; for(let k=0;k<8;k++)r[d+k]=aIn[s+k]; }
    else if(op===2){ const s=((x>>8)&3)*8; for(let k=0;k<8;k++)r[d+k]=r[s+k]; } else if(op===3){ const k=askAt.get(aKey(r,d)); if(k!==undefined&&!((aCan[b+(k>>5)]>>>(k&31))&1)){ aCan[b+(k>>5)]|=1<<(k&31); sum+=askL[k]; n++; } } }
  aSum[i]=sum; aN[i]=n; }
function aIns(){ return ((aR()*5)|0)|(((aR()*16)|0)<<4)|(((aR()*16)|0)<<8)|(((aR()*16)|0)<<12); }
function askMut(p){ let a=null; for(let q=0;q<p.length;q++) if(aR()<ASK_MU){ if(a===null)a=Array.from(p); const f=(aR()*4)|0, sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0); a[q]=(a[q]&~(15<<sh))|(v<<sh); }
  if(aR()<ASK_INS&&p.length<ASK_CAP){ if(a===null)a=Array.from(p); a.splice((aR()*(a.length+1))|0,0,aIns()); } if(aR()<ASK_DEL&&p.length>1){ if(a===null)a=Array.from(p); a.splice((aR()*a.length)|0,1); }
  if(aR()<ASK_DUP){ if(a===null)a=Array.from(p); const l=1+((aR()*Math.min(12,a.length))|0), f=(aR()*(a.length-l+1))|0; if(a.length+l<=ASK_CAP)a.splice((aR()*(a.length+1))|0,0,...a.slice(f,f+l)); } return a===null?p:Uint16Array.from(a); }
function askBirth(i,pa){ const from=(pa>=0&&pa<N&&aProg[pa]!==null)?pa:-1; aGen[i]=from<0?0:aGen[from]+1; if(from<0){ aProg[i]=ASK_F0; askEval(i); return; } const q=askMut(aProg[from]); aProg[i]=q; if(q===aProg[from]){ aCan.copyWithin(i*ASK_FW,from*ASK_FW,from*ASK_FW+ASK_FW); aSum[i]=aSum[from]; aN[i]=aN[from]; } else askEval(i); }
function askMove(w,r){ aGen[w]=aGen[r]; aProg[w]=aProg[r]; aProg[r]=null; aCan.copyWithin(w*ASK_FW,r*ASK_FW,r*ASK_FW+ASK_FW); aSum[w]=aSum[r]; aN[w]=aN[r]; }
function askAdd(o,lev){ const key=aKey(aTmp,0); if(askKnown.has(key))return false; let z=true, f=true; for(let x=0;x<8;x++){ if(aTmp[x]!==0)z=false; if(aTmp[x]!==0xFFFFFFFF)f=false; } if(z||f)return false; let k=-1; for(let q=0;q<ASK_M;q++) if(!askOn[q]){ k=q; break; }
  if(k<0){ for(let q=0;q<ASK_M;q++) if(askMast[q]>0&&(k<0||askMast[q]<askMast[k]))k=q; if(k<0)return false; askAt.delete(aKey(askW,k*8)); }   /* full: the oldest mastered ask makes room */
  askW.set(aTmp,k*8); askL[k]=lev; askOn[k]=1; askMast[k]=0; askAt.set(key,k); askKnown.add(key); return true; }
function askGrow(){ if(!askInit){ askInit=true; let h=0; for(let i=0;i<N;i++) if(palive[i])h=(Math.imul(h,31)+((px[i]*64)|0)+((py[i]*4096)|0))|0; askS=h||1; for(let v=0;v<8;v++)askKnown.add(aKey(aIn,v*8)); for(let i=0;i<N;i++) if(palive[i]&&aProg[i]===null)aProg[i]=ASK_F0; }
  const c=new Int32Array(ASK_M); let al=0; for(let i=0;i<N;i++){ if(!palive[i])continue; al++; for(let f=0;f<ASK_FW;f++){ let v=aCan[i*ASK_FW+f]; while(v!==0){ const t=v&-v; c[f*32+31-Math.clz32(t)]++; v^=t; } } }
  let open=0; for(let k=0;k<ASK_M;k++){ if(!askOn[k])continue; if(askMast[k]===0&&c[k]>=0.1*al&&al>=50){ askMast[k]=++askN; askPW.push(askW.slice(k*8,k*8+8)); askPL.push(askL[k]); if(askL[k]>askTop)askTop=askL[k]; } if(askMast[k]===0)open++; }
  let made=false; const m=askPW.length; for(let t=0;t<400&&open<ASK_M/2;t++){ let a=(aR()*(m+8))|0, b=(aR()*(m+8))|0; if(m>40&&a>=8&&aR()<0.7)a=8+m-1-((aR()*40)|0); const A=a<8?aIn:askPW[a-8], ao=a<8?a*8:0, B=b<8?aIn:askPW[b-8], bo=b<8?b*8:0, la=a<8?0:askPL[a-8], lb=b<8?0:askPL[b-8];
    for(let x=0;x<8;x++)aTmp[x]=~(A[ao+x]&B[bo+x]); if(askAdd(0,1+Math.max(la,lb))){ open++; made=true; } }
  if(made)for(let i=0;i<N;i++) if(palive[i])askEval(i);
  let H=0, L=0, S=0, D=0, best=-1; for(let i=0;i<N;i++){ if(!palive[i])continue; H+=aN[i]; S+=aSum[i]; if(aProg[i]!==null)L+=aProg[i].length; if(best<0||aSum[i]>aSum[best])best=i; } for(let k=0;k<ASK_M;k++) if(askOn[k]&&c[k]>=0.1*al)D++;
  const E=tEv; E.aMast=askN; E.aTop=askTop; E.aDone=D; E.aHeld=+(H/Math.max(1,al)).toFixed(2); E.aLev=+(S/Math.max(1,al)).toFixed(1); E.aLen=+(L/Math.max(1,al)).toFixed(1); E.aBest=best>=0?aN[best]:0; }
function askWork(){ let b=-1; for(let i=0;i<N;i++) if(palive[i]&&(b<0||aSum[i]>aSum[b]))b=i; if(b<0||aProg[b]===null)return 0; const p=aProg[b], s=aSum[b]; let w=0; for(let q=0;q<p.length;q++){ const c=p.slice(); c[q]=4; aProg[b]=c; askEval(b); if(aSum[b]!==s)w++; } aProg[b]=p; askEval(b); return w; }   /* instructions whose loss loses an ask */
function askB64(u){ return btoa(bytesStr(new Uint8Array(u.buffer,u.byteOffset,u.byteLength))); } function askU(s,C){ const b=atob(s), u=new Uint8Array(b.length); for(let q=0;q<b.length;q++)u[q]=b.charCodeAt(q); return new C(u.buffer); }
let askTab=null; function askRow(i){ if(askTab===null)askTab={m:new Map(),t:[]}; const p=aProg[i]||ASK_F0; let k=askTab.m.get(p); if(k===undefined){ k=askTab.t.length; askTab.t.push(askB64(p)); askTab.m.set(p,k); } return k; }
function askSave(){ const t=askTab===null?[]:askTab.t; askTab=null; const P=new Uint32Array(askPW.length*8); askPW.forEach((w,q)=>P.set(w,q*8)); return {v:1,s:askS,n:askN,top:askTop,w:askB64(askW),l:Array.from(askL),on:Array.from(askOn),m:Array.from(askMast),pw:askB64(P),pl:askPL.slice(),t}; }
function askLoad(A){ if(!A||A.v!==1)return; try{ const w=askU(A.w,Uint32Array), P=askU(A.pw,Uint32Array); if(w.length!==askW.length)return; askW.set(w); for(let k=0;k<ASK_M;k++){ askL[k]=A.l[k]|0; askOn[k]=A.on[k]|0; askMast[k]=A.m[k]|0; } askInit=true; askS=A.s|0; askN=A.n|0; askTop=A.top|0; askPW.length=0; askPL.length=0; askAt.clear(); askKnown.clear();
    for(let v=0;v<8;v++)askKnown.add(aKey(aIn,v*8)); for(let q=0;q*8<P.length;q++){ const x=P.slice(q*8,q*8+8); askPW.push(x); askPL.push(A.pl[q]|0); askKnown.add(aKey(x,0)); } for(let k=0;k<ASK_M;k++) if(askOn[k]){ const y=aKey(askW,k*8); askAt.set(y,k); askKnown.add(y); } for(let i=0;i<N;i++) if(palive[i])askEval(i); }catch(_){} }
'''
r("if(TASK_OPEN&&__tk('__TASK_ZREFUSE',-1)<0) TASK_ZREFUSE=50;",CODE+"if(TASK_OPEN&&__tk('__TASK_ZREFUSE',-1)<0) TASK_ZREFUSE=50;")
r("function taskMove(w,r){ const a=w*4, b=r*4;","function taskMove(w,r){ const a=w*4, b=r*4; if(ASK_ON)askMove(w,r);")
r("  if(__mindLatch!==false){ if(parentA>=0&&parentA<N)mindBirth(i,parentA); else pMindW[i]=0; }","  if(ASK_ON)askBirth(i,parentA===undefined?-1:parentA);   /* #701 */\n  if(__mindLatch!==false){ if(parentA>=0&&parentA<N)mindBirth(i,parentA); else pMindW[i]=0; }",2)
r("rOrd[m]=i; rSc[m]=rScore(i); m++; } }","rOrd[m]=i; rSc[m]=ASK_ON&&ASK_B>0?rScore(i)*Math.exp(ASK_B*aSum[i]):rScore(i); m++; } }")
r("  if(tick%45===0)compact();","  if(ASK_ON&&tick%ASK_EV===0)askGrow();   /* #701 */\n  if(tick%45===0)compact();")
r("pProvision[i],keys,ri,pMode[i]|0]);","pProvision[i],keys,ri,pMode[i]|0]); if(ASK_ON)rows[rows.length-1].push(askRow(i),aGen[i]);   /* #701 */")
r("  return JSON.stringify({v:1,fp,ticks:genome.totalTicks|0,W,H,DIMS,MEM:MEM_SIZE,rows,nk,genes,obj,world,run});","  if(ASK_ON)world.ask=askSave();\n  return JSON.stringify({v:1,fp,ticks:genome.totalTicks|0,W,H,DIMS,MEM:MEM_SIZE,rows,nk,genes,obj,world,run});")
r("    pGenome[i]=g; pProg[i]=g.vmProgram;\n    const ri=R[16];","    pGenome[i]=g; pProg[i]=g.vmProgram;\n    if(ASK_ON&&P.world&&P.world.ask&&Array.isArray(P.world.ask.t)&&typeof P.world.ask.t[R[18]]==='string'){ try{ aProg[i]=askU(P.world.ask.t[R[18]],Uint16Array); aGen[i]=R[19]|0; }catch(_){} }   /* #701 */\n    const ri=R[16];")
r("  const Wd=(P.world&&typeof P.world==='object')?P.world:{};   // #369","  const Wd=(P.world&&typeof P.world==='object')?P.world:{};   // #369\n  if(ASK_ON)askLoad(Wd.ask);   /* #701 */")
open(dst,'w').write(s)
