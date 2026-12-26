# #724: python3 patch.py engine.html > x-B.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("ASK_M=Math.max(64,(__tk('__TASK_ASKLIST',2048)|0)&~31),","ASK_M=Math.max(64,(__tk('__TASK_ASKLIST',8192)|0)&~31), ASK_OPEN=Math.min(ASK_M/2,Math.max(16,__tk('__TASK_ASKOPEN',1024)|0)),   /* #724: ROOM TO GROW. A region leaves at most ASK_OPEN asks unmastered at once; the other places are for what it has mastered. With 2,048 places the list filled at about 900 skills a creature, the oldest mastered ask was then dropped for every new one, and growth became exchange (lab/port/out-724). TASK_ASKLIST=2048 TASK_ASKCAP=8000 restores */")
r("ASK_CAP=8000,","ASK_CAP=Math.min(60000,Math.max(100,__tk('__TASK_ASKCAP',32000)|0)),")
r("for(let t=0;t<400&&open<ASK_M/2;t++)","for(let t=0;t<400&&open<ASK_OPEN;t++)")
# the save: circuits as differences
i=s.index("function askRow(i){ if(askTab===null){"); j=s.index("function askSave(){",i)
s=s[:i]+'''/* #724: A CIRCUIT IS SAVED AS ITS DIFFERENCES FROM THE ONE BEFORE IT IN THE TABLE. Relatives differ in a few places in a hundred, and whole circuits of 8,000 instructions would have made a save of 40 MB of text. '=' then pieces: C n (copy n instructions
   of the one before), S n (skip n of them), H hex (these are new), n in base 36. */
function askDiff(p,r){ const n=p.length, m=r.length; let i=0, j=0, lit='', sk=0, o='=', bad=0; const hx=v=>(v+65536).toString(16).slice(1), fl=()=>{ if(lit!==''){ o+='H'+lit; lit=''; } if(sk>0){ o+='S'+sk.toString(36); sk=0; } }, eq=(a,b)=>{ let c=0; while(c<6&&a+c<n&&b+c<m&&p[a+c]===r[b+c])c++; return c===6||(a+c===n&&c>0); };
  while(i<n){ let c=0; while(i+c<n&&j+c<m&&p[i+c]===r[j+c])c++; if(c>=6||(c>0&&i+c===n)){ fl(); o+='C'+c.toString(36).toUpperCase().toLowerCase(); i+=c; j+=c; bad=0; continue; }
    let A=-1, B=0; if(bad<64)for(let q=1;q<=32&&A<0;q++)for(let a=Math.max(0,q-16);a<=Math.min(q,16);a++) if(i+a<n&&eq(i+a,j+q-a)){ A=a; B=q-a; break; }
    if(A<0){ bad++; lit+=hx(p[i++]); if(j<m){ sk++; j++; } continue; } for(let a=0;a<A;a++)lit+=hx(p[i++]); sk+=B; j+=B; }
  sk=0; fl(); return o; }
function askPatch(t,r){ const a=[]; let j=0; for(const k of t.slice(1).match(/[CSH][0-9a-z]+/g)||[]){ const x=k.slice(1); if(k[0]==='H'){ for(let q=0;q<x.length;q+=4)a.push(parseInt(x.slice(q,q+4),16)); } else { const n=parseInt(x,36); if(!(n>0)||j+n>r.length)throw new Error('ask table'); if(k[0]==='C')for(let q=0;q<n;q++)a.push(r[j+q]); j+=n; } } return Uint16Array.from(a); }
function askOpen(A){ if(A.d===undefined){ const d=[]; for(const t of A.t)d.push(typeof t!=='string'?null:t[0]==='='?askPatch(t,d[d.length-1]):askUnhex(t)); A.d=d; } return A.d; }
function askCmp(a,b){ const n=Math.min(a.length,b.length); for(let q=0;q<n;q++) if(a[q]!==b[q])return a[q]-b[q]; return a.length-b.length; }
function askRow(i){ if(askTab===null){ /* #718: relatives side by side and each circuit once */ const m=new Map(), t=[]; for(let q=0;q<N;q++) if(palive[q])m.set(aProg[q]||ASK_F0,0); let last=null; for(const p of [...m.keys()].sort(askCmp)){ if(last===null||askCmp(p,last)!==0){ const h=last===null?null:askDiff(p,last); t.push(h!==null&&h.length<p.length*4?h:askHex(p)); last=p; } m.set(p,t.length-1); } askTab={m,t}; }
  const p=aProg[i]||ASK_F0; let k=askTab.m.get(p); if(k===undefined){ k=askTab.t.length; askTab.t.push(askHex(p)); askTab.m.set(p,k); } return k; }
'''+s[j:]
r(".toString(36).toUpperCase().toLowerCase()",".toString(36)")
# the save: only the places that are used
r("const o={v:ASK_RG>1?2:1,s:askS,n:askN,top:askTop,w:askB64(askW),l:Array.from(askL),on:Array.from(askOn),m:Array.from(askMast),","let om=64; for(let k=0;k<ASK_MM;k++) if(askOn[k]&&k%ASK_M>=om)om=k%ASK_M+1; const cut=(a,z)=>{ const y=new a.constructor(ASK_RG*om*z); for(let g=0;g<ASK_RG;g++)y.set(a.subarray(g*ASK_M*z,(g*ASK_M+om)*z),g*om*z); return y; };   /* #724: only the places in use */ const o={v:ASK_RG>1?2:1,s:askS,n:askN,top:askTop,w:askB64(cut(askW,8)),l:Array.from(cut(askL,1)),on:Array.from(cut(askOn,1)),m:Array.from(cut(askMast,1)),")
r(",t,hx:1};",",t,hx:2};")
r("aProg[i]=P.world.ask.hx===1?askUnhex(P.world.ask.t[R[18]]):askU(P.world.ask.t[R[18]],Uint16Array);","aProg[i]=P.world.ask.hx===2?askOpen(P.world.ask)[R[18]]:P.world.ask.hx===1?askUnhex(P.world.ask.t[R[18]]):askU(P.world.ask.t[R[18]],Uint16Array);")
# the evaluator: the same answers, without a double-keyed Map lookup at every output
i=s.index("function askEval(i){"); j=s.index("function aIns(){",i)
s=s[:i]+'''/* #724: a region's asks as a flat table (two 32-bit halves of aKey, then the place), built again when the list has changed; and the eight words written out. Same answers as aKey and askAt. */
const ASK_HB=(()=>{ let b=8; while((1<<b)<ASK_M*4)b++; return b; })(), askHa=askEach(()=>new Int32Array(ASK_ON?1<<ASK_HB:1)), askHb=askEach(()=>new Int32Array(ASK_ON?1<<ASK_HB:1)), askHv=askEach(()=>new Uint16Array(ASK_ON?1<<ASK_HB:1)), askDirty=askEach(()=>true);
function askTable(g){ const A=askHa[g], B=askHb[g], V=askHv[g], K=(1<<ASK_HB)-1; V.fill(0); for(const [key,k] of askAt[g]){ const lo=key%2097152, hi=((key-lo)/2097152)|0; let x=(hi^lo)&K; while(V[x]!==0)x=(x+1)&K; A[x]=hi; B[x]=lo; V[x]=k+1; } askDirty[g]=false; }
function askEval(i){ const g0=aRg[i], lb=g0*ASK_M, p=aProg[i], b=i*ASK_FW; aCan.fill(0,b,b+ASK_FW); aSum[i]=0; aN[i]=0; if(p===null)return; if(askDirty[g0])askTable(g0); const HA=askHa[g0], HB=askHb[g0], HV=askHv[g0], K=(1<<ASK_HB)-1, r=aReg; r.fill(0); let sum=0, n=0;
  for(let q=0, e=p.length;q<e;q++){ const x=p[q], op=x&15, d=(x>>1)&24; if(op===1){ const s=(x>>5)&24, t=(x>>9)&24; r[d]=~(r[s]&r[t]); r[d+1]=~(r[s+1]&r[t+1]); r[d+2]=~(r[s+2]&r[t+2]); r[d+3]=~(r[s+3]&r[t+3]); r[d+4]=~(r[s+4]&r[t+4]); r[d+5]=~(r[s+5]&r[t+5]); r[d+6]=~(r[s+6]&r[t+6]); r[d+7]=~(r[s+7]&r[t+7]); }
    else if(op===3){ let h=2166136261, g=0x9E3779B9|0; for(let y=d;y<d+8;y++){ const v=r[y]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } const lo=g>>>11; let y=(h^lo)&K, k; while((k=HV[y])!==0&&(HA[y]!==h||HB[y]!==lo))y=(y+1)&K;
      if(k!==0){ k--; const f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; sum+=askL[lb+k]; n++; } } }
    else if(op===0){ const s=(x>>5)&56; for(let k=0;k<8;k++)r[d+k]=aIn[s+k]; } else if(op===2){ const s=(x>>5)&24; for(let k=0;k<8;k++)r[d+k]=r[s+k]; } }
  aSum[i]=sum; aN[i]=n; }
'''+s[j:]
r("askAt[g].set(key,k); askLv[g].set(key,lev);","askAt[g].set(key,k); askDirty[g]=true; askLv[g].set(key,lev);")
r("askAt[g].delete(aKey(askW,(B+k)*8)); }","askAt[g].delete(aKey(askW,(B+k)*8)); askDirty[g]=true; }")
r("askPL[g].length=0; at.clear();","askPL[g].length=0; at.clear(); askDirty[g]=true;")
r("if(made)for(let i=0;i<N;i++) if(palive[i]&&aRg[i]===g)askEval(i);","if(made){ const same=new Map(); for(let i=0;i<N;i++) if(palive[i]&&aRg[i]===g){ const f=same.get(aProg[i]); if(f===undefined){ askEval(i); same.set(aProg[i],i); } else { aCan.copyWithin(i*ASK_FW,f*ASK_FW,f*ASK_FW+ASK_FW); aSum[i]=aSum[f]; aN[i]=aN[f]; } } }   /* #724: one circuit, one run */")
sys.stdout.write(s)
