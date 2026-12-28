# #734: the same answers for less at sixteen inputs. python3 fast.py in out   (in: simd.py, wide.py applied)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# the pool of ends and the word being tried stand in the same memory
r("function askMem(W,ni){ const n=ASK_REG*W; askX=null;","let askTo=0, askPo=0; function askMem(W,ni){ const n=ASK_REG*W, np=ASK_POOL*(ASK_TAIL+ASK_REG)*W; askX=null; aTmp=new Uint32Array(W);")
r("Math.ceil((128+4*W*(ASK_REG+ni))/65536)","Math.ceil((128+4*(W*(ASK_REG+ni+1)+np))/65536)"); r("askL=new Uint32Array(M.buffer,0,32); }catch","askL=new Uint32Array(M.buffer,0,32); askTo=32+n+ni*W; askPo=askTo+W; aTmp=new Uint32Array(M.buffer,4*askTo,W); askPr=new Uint32Array(M.buffer,4*askPo,np); }catch")
r("aIn=new Uint32Array(ni*W); askL=new Uint32Array(32); }","aIn=new Uint32Array(ni*W); askL=new Uint32Array(32); askPr=new Uint32Array(np); }")
r("askMem(W,n); askRx=null; aTmp=new Uint32Array(W);","askMem(W,n); askRx=null;"); r(" askPr=new Uint32Array(ASK_POOL*(ASK_TAIL+ASK_REG)*W);","")
r("if(askX!==null&&w===aReg){ askX.k(128+4*o,4*n,0); return; }","const b=askWho(w); if(b>0){ askX.k(4*(b+o),4*n,0); return; }")
r("function askLeast(w,o,n){ if(askX!==null&&w===aReg)while(n>=64){ const h=n>>1; if(w[o]!==w[o+h]||askX.s(128+4*o,128+4*(o+h),4*h)===0)return n; n=h; }","function askWho(w){ return askX===null?0:w===aReg?32:w===aTmp?askTo:0; } function askLeast(w,o,n){ const b=n>=64?askWho(w):0; if(b>0)while(n>=64){ const h=n>>1; if(w[o]!==w[o+h]||askX.s(4*(b+o),4*(b+o+h),4*h)===0)return n; n=h; }")
r("for(let k=0;k<W;k++)aTmp[k]=~(askPr[a+k]&askPr[b+k]); }","if(askX!==null&&W>=32)askX.n(4*askTo,4*(askPo+a),4*(askPo+b),4*W); else for(let k=0;k<W;k++)aTmp[k]=~(askPr[a+k]&askPr[b+k]); }")
# a grade is worked out on as many words as say it all, for the function and its opposite at once; past twelve inputs it stops when the sum is well past the noise line
i=s.index("function askSz(off,m,neg){"); j=s.index("let askM=0; function askGrade(",i); s=s[:i]+"""let askLim=Infinity, askRun=0, aP=0, aQ=0; function askTwo(a,b,A,B){ return a<0&&b<0?(a===-1?0:1):a===-1?b+4:b===-1?a+5:a===-2?1+B:b===-2?2+A:a+b+4; }
/* the least of a table's 2^m places, by halves on its last input: aP the size of what it says, aQ of its opposite; -1 never, -2 always */
function askSz(off,m){ if(m===5){ const x=askGw[off]; if(x===0){ aP=-1; aQ=-2; return; } if(x===0xFFFFFFFF){ aP=-2; aQ=-1; return; } aP=taskSz5(x|0); aQ=taskSz5(~x); askRun+=Math.min(aP,aQ)+4; return; } if(askRun>askLim){ aP=aQ=9; return; }
  const h=1<<(m-6), u=askGw[off], v=askGw[off+h]; if(u===v){ let x=1; while(x<h&&askGw[off+x]===askGw[off+h+x])x++; if(x>=h){ askSz(off,m-1); return; } } askSz(off,m-1); const p=aP, q=aQ; let c=false; if((u^v)===-1){ let x=1; while(x<h&&(askGw[off+x]^askGw[off+h+x])===-1)x++; c=x>=h; } if(c){ aP=q; aQ=p; } else askSz(off+h,m-1); const r=aP, s=aQ; aP=askTwo(p,r,q,s); aQ=askTwo(q,s,p,r); }
const ASK_NZ=__tk('__TASK_ASKNOISE',4); """+s[j:]; r("const ASK_NZ=__tk('__TASK_ASKNOISE',4); function askHard()","function askHard()")
r("askGw.set(w); const V=5+(31-Math.clz32(askOW)); const z=Math.min(askSz(0,V,false),askSz(0,V,true)); let m=0; for(let v=0;v<askNI;v++){","const OW=askLeast(w,0,askOW), V=5+(31-Math.clz32(OW)); if(OW===askOW)askGw.set(w); else for(let x=0;x<OW;x++)askGw[x]=w[x]; let m=0; for(let v=0;v<V;v++){")
r("for(let x=0;x<askOW&&!d;x++)d=(((askGw[x]>>>h)^askGw[x])&K)!==0; } else { const h=1<<(v-5); for(let x=0;x<askOW&&!d;x++) if(!(x&h))d=askGw[x]!==askGw[x|h]; }","for(let x=0;x<OW&&!d;x++)d=(((askGw[x]>>>h)^askGw[x])&K)!==0; } else { const h=1<<(v-5); for(let y=0;y<OW&&!d;y+=2*h)for(let x=y;x<y+h;x++) if(askGw[x]!==askGw[x+h]){ d=true; break; } }")
r("if(d)m++; } askM=m; return z; }","if(d)m++; } askM=m; askLim=m>12?1.25*askZN[m]/ASK_NZ:Infinity; askRun=0; askSz(0,V); return askRun>askLim?askZN[m]:Math.min(aP,aQ); }")
# an IN or a COPY of a wide word is one move within the memory
r("else if(op===0){ const s=((x>>8)&15)%I*W; for(let k=0;k<W;k++)r[d+k]=aIn[s+k]; } else if(op===2){ const s=((x>>8)&ARM)*W; for(let k=0;k<W;k++)r[d+k]=r[s+k]; } }","else if(op===0)askMv(d,ASK_REG*W+((x>>8)&15)%I*W,W); else if(op===2)askMv(d,((x>>8)&ARM)*W,W); }")
r("const f=((x>>8)&15)%askNI*W; for(let k=0;k<W;k++)r[d+k]=aIn[f+k]; } else if(op===2){ for(let k=0;k<W;k++)r[d+k]=r[s+k]; } }","askMv(d,ASK_REG*W+((x>>8)&15)%askNI*W,W); } else if(op===2)askMv(d,s,W); }")
r("function askNand(d,s,t,W){","let askAll=null; function askMv(d,s,W){ if(askAll!==null&&W>=32){ askAll.copyWithin(32+d,32+s,32+s+W); return; } const n=ASK_REG*W, w=s<n?aReg:aIn, f=s<n?s:s-n, r=aReg; for(let k=0;k<W;k++)r[d+k]=w[f+k]; }   /* a register, or past them an input */ function askNand(d,s,t,W){")
r("askX=null; aTmp=new Uint32Array(W);","askX=askAll=null; aTmp=new Uint32Array(W);"); r("askTo=32+n+ni*W;","askAll=new Uint32Array(M.buffer); askTo=32+n+ni*W;"); r("}catch(e){ askX=null; } }","}catch(e){ askX=askAll=null; } }")
# a circuit's last block is short: that is where the new instructions go, and a copy runs it again
r("const ASK_BL=512,","const ASK_BL=256,"); r("const m=o.length>>1, k=askBlock(","const m=f===L.length-1?o.length-48:o.length>>1, k=askBlock(")
open(sys.argv[2],'w').write(s)
