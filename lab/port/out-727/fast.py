# #727, first part: THE SAME CIRCUITS, CHEAPER. A circuit keeps the keys of everything it shows and its registers near its end. python3 fast.py in.html out.html   (in = out-726/x-C)
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("function askEval(i){"); j=s.index("function aIns(){",i)
s=s[:i]+"""/* #727: a circuit is run once. What it shows (the key of each output, two halves) is kept with it (p.k), and so are its registers ASK_CP places before its end: new instructions go in among the last, so a child nearly always differs from its parent only after that point and is run from there; and when a
   region's list changes, a circuit's keys are looked up again and nothing is run. Same answers as running it all. */
const ASK_CP=128; let askKa=new Int32Array(4096), askKb=new Int32Array(4096);
function askKeys(p,par){ const r=aReg, e=p.length, M=par?par.k:undefined; let q=0, n=0, c=0, R=null, nc=0; r.fill(0); if(M!==undefined&&M.c>0&&M.c<=e){ const a=M.c; let x=0; while(x<a&&p[x]===par[x])x++; if(x===a){ q=a; n=M.nc; r.set(M.r); if(askKa.length<n+e-a){ askKa=new Int32Array(2*(n+e)); askKb=new Int32Array(2*(n+e)); } askKa.set(M.a.subarray(0,n)); askKb.set(M.b.subarray(0,n)); c=a; R=M.r; nc=n; } } if(askKa.length<n+e-q){ askKa=new Int32Array(2*(n+e)); askKb=new Int32Array(2*(n+e)); }
  const A=askKa, B=askKb, cp=e-ASK_CP; for(;q<e;q++){ if(q===cp&&q>c){ c=q; R=r.slice(); nc=n; } const x=p[q], op=x&15, d=(x>>1)&24; if(op===1){ const s=(x>>5)&24, t=(x>>9)&24; r[d]=~(r[s]&r[t]); r[d+1]=~(r[s+1]&r[t+1]); r[d+2]=~(r[s+2]&r[t+2]); r[d+3]=~(r[s+3]&r[t+3]); r[d+4]=~(r[s+4]&r[t+4]); r[d+5]=~(r[s+5]&r[t+5]); r[d+6]=~(r[s+6]&r[t+6]); r[d+7]=~(r[s+7]&r[t+7]); }
    else if(op===3){ let h=2166136261, g=0x9E3779B9|0; for(let y=d;y<d+8;y++){ const v=r[y]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } A[n]=h; B[n++]=g>>>11; }
    else if(op===0){ const s=(x>>5)&56; for(let k=0;k<8;k++)r[d+k]=aIn[s+k]; } else if(op===2){ const s=(x>>5)&24; for(let k=0;k<8;k++)r[d+k]=r[s+k]; } }
  return p.k={a:A.slice(0,n),b:B.slice(0,n),c,r:R,nc}; }
function askEval(i,par){ const g0=aRg[i], lb=g0*ASK_M, p=aProg[i], b=i*ASK_FW; aCan.fill(0,b,b+ASK_FW); aSum[i]=0; aN[i]=0; if(p===null)return; if(askDirty[g0])askTable(g0); const HA=askHa[g0], HB=askHb[g0], HV=askHv[g0], K=(1<<ASK_HB)-1, M=p.k!==undefined?p.k:askKeys(p,par), A=M.a, B=M.b; let sum=0, n=0;
  for(let q=0, e=A.length;q<e;q++){ const h=A[q], lo=B[q]; let y=(h^lo)&K, k; while((k=HV[y])!==0&&(HA[y]!==h||HB[y]!==lo))y=(y+1)&K; if(k!==0){ k--; const f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; sum+=askPay[lb+k]; n++; } } }
  aSum[i]=sum; aN[i]=n; }
"""+s[j:]
r("aN[i]=aN[from]; } else askEval(i); }","aN[i]=aN[from]; } else askEval(i,aProg[from]); }")
# the pool: from the kept registers; a level is what is known of a register's function there, else 0 (levels are read by nothing when a skill counts by what it makes)
r("askRun(p,p.length-1,askLv[g],p.length-n,askPc);","askRun(p,p.length-1,askLv[g],p.length-n,askPc,ASK_PAYG);")
r("function askRun(p,e,lv,rec,z){ const r=aReg, l=askNl; r.fill(0); l[0]=l[1]=l[2]=l[3]=0;\n  for(let q=0;q<=e;q++){","function askRun(p,e,lv,rec,z,near){ const r=aReg, l=askNl; r.fill(0); l[0]=l[1]=l[2]=l[3]=0; let q0=0; if(near){ const M=p.k!==undefined?p.k:askKeys(p); r.fill(0); if(M.c>0&&M.c<=rec){ q0=M.c; r.set(M.r); for(let k=0;k<4;k++)l[k]=lv.get(aKey(r,k*8))||0; } }\n  for(let q=q0;q<=e;q++){")
open(sys.argv[2],'w').write(s)
