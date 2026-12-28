#!/usr/bin/env python3
# #735: on top of xB (in place of lean.py): a reload runs a circuit straight through and writes registers down only where they are kept; at wide tables one block in 32 is kept, not 8. python3 lean2.py xB.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askBlock(o,e,i,end){","function askBlock(o,e,i,end,go){"); r("if(e!==askRx||r!==askRr)r.set(e); let n=0;","if(go!==true&&(e!==askRx||r!==askRr))r.set(e); let n=0;")
r("for(;j<n;j++)((j&7)===0?K:D).add(B[j]); }","for(;j<n;j++)((j&M)===0?K:D).add(B[j]); }"); r("function askThin(){ const K=","function askThin(){ const M=askEvery(), K=")
r("function askChunk(P){ const p=P.raw, out=[]; let i=askS0;","""const askEvery=()=>askOW>=512?31:7;   /* of a circuit's blocks one in this many (and one) keeps its registers: 128 KB each at sixteen inputs */
function askChunk(P){ const p=P.raw, out=[], M=askEvery(); let i=askS0, live=false;""")
r("if(k===null){ k=askBlock(p.slice(f,q),askAtB(out,out.length),i,q>=p.length);","if(k===null){ const n=out.length; let e=null; if(!live){ e=askAtB(out,n); aReg.set(e); askRx=null; } if((n&M)!==0)e=null; else if(e===null)e=aReg.slice(); k=askBlock(p.slice(f,q),e,i,true,true); live=true;")
r("L.push(k); askInN++; } out.push(k);","L.push(k); askInN++; } else live=false; out.push(k);")
r("since it says","since it says") if False else None
r("/* one that comes whole, from a save: cut where its own content says, so that relatives are cut alike and share again */","/* one that comes whole, from a save: cut where its own content says, so that relatives are cut alike and share again. It is run straight through (live: aReg holds the registers where out ends) and they are written down only at the blocks that keep them: every block's at once were two gigabytes on a reload at sixteen inputs (#734) */")
open(sys.argv[2],'w').write(s)
