#!/usr/bin/env python3
# #766: the pool from which asks are made keeps each value once (NOT IN THE ENGINE, see PREREG.md).  python3 pool.py in.html out.html    the same world and the same save
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# --- the pool: 256 circuits' last twenty places, sixteen registers each, were 9,216 tables of 8 KB; two thirds of them are the same as another
r("function askMem(W,ni){ const n=ASK_REG*W, np=ASK_POOL*(ASK_TAIL+ASK_REG)*W; askX=askAll=null;",
"""/* #766: askPr holds each table once (relatives hold mostly the same) and gets room for 1,024 more when it is full; it was 76 MB of a universe at sixteen inputs. A NEW memory is made and the old one copied, never memory.grow(): that detaches the buffer, and after one detached buffer V8 checks for it at every read of every typed array there is; the whole engine ran 8% slower */
let askMm=null, askPz=0; function askViews(){ const W=askW0, ni=askN0, n=ASK_REG*W, b=askMm.buffer; aReg=new Uint32Array(b,128,n); aIn=new Uint32Array(b,128+4*n,ni*W); askL=new Uint32Array(b,0,32); askAll=new Uint32Array(b); aTmp=new Uint32Array(b,4*askTo,W); askPr=new Uint32Array(b,4*askPo,askPz*W); } let askW0=8, askN0=5;
function askMore(){ const W=askW0, z=Math.min(ASK_POOL*(ASK_TAIL+ASK_REG),askPz+1024); if(askX!==null){ const o=askAll, M=new WebAssembly.Memory({initial:Math.ceil(4*(askPo+z*W)/65536)}); askX=new WebAssembly.Instance(askMod,{e:{m:M}}).exports; askMm=M; askPz=z; askViews(); askAll.set(o); } else { const o=askPr; askPz=z; askPr=new Uint32Array(z*W); askPr.set(o); } }
function askMem(W,ni){ askW0=W; askN0=ni; askPz=Math.min(ASK_POOL*(ASK_TAIL+ASK_REG),W>=512?2048:ASK_POOL*(ASK_TAIL+ASK_REG)); const n=ASK_REG*W, np=askPz*W; askX=askAll=null;""")
r("const M=new WebAssembly.Memory({initial:Math.ceil((128+4*(W*(ASK_REG+ni+1)+np))/65536)}); askX=","const M=askMm=new WebAssembly.Memory({initial:Math.ceil((128+4*(W*(ASK_REG+ni+1)+np))/65536)}); askX=")
r("aReg=new Uint32Array(M.buffer,128,n); aIn=new Uint32Array(M.buffer,128+4*n,ni*W); askL=new Uint32Array(M.buffer,0,32); askAll=new Uint32Array(M.buffer); askTo=32+n+ni*W; askPo=askTo+W; aTmp=new Uint32Array(M.buffer,4*askTo,W); askPr=new Uint32Array(M.buffer,4*askPo,np); }catch(e)","askTo=32+n+ni*W; askPo=askTo+W; askViews(); }catch(e)")
r("function askFill(L){ askPc=0; if(L.length===0)return; const r=aReg, W=askOW, Q=","const askPm=new Map(); function askPool(d,W){ const y=aKey(aReg,d,W); let c=askPm.get(y); if(c===undefined){ c=askPm.size; if(c>=askPz)askMore(); askPm.set(y,c); askPr.set(aReg.subarray(d,d+W),c*W); } return c; }\nfunction askFill(L){ askPc=0; askPm.clear(); if(L.length===0)return; const W=askOW, Q=")
r("{ let c=askPc*(ASK_TAIL+ASK_REG), first=true;","{ let first=true;")
r("{ askPr.set(r.subarray(d*W,d*W+W),c*W); Q[d]=c++; }","Q[d]=askPool(d*W,W);")
r("let askPr=new Uint32Array(ASK_ON?ASK_POOL*(ASK_TAIL+ASK_REG)*8:0), askPc=0;","let askPr=new Uint32Array(0), askPc=0;")
open(sys.argv[2],'w').write(s)
