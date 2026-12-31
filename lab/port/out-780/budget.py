#!/usr/bin/env python3
# #780: A SIZE A DEVICE CAN HOLD.   python3 budget.py ROOT    applies forget.py to ROOT/engine.html, with the size taken from what the device reports, and has universe.html and sim.worker.js pass that on
# 400,000 instructions a circuit where 4 GB or less, or nothing, is reported; 100,000 more a GB above that, to 32 GB (3,200,000). The page tells the worker (d.mem), so a rig's DEVMEM holds.
import sys,subprocess,os
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))
def ed(f,L):
    p=os.path.join(R,f); s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
subprocess.check_call(['python3',H+'/forget.py',R+'/engine.html',R+'/engine.html'])
ed('engine.html',[("const ASK_KEEP=Math.max(0,__tk('__TASK_ASKKEEP',400000)|0);","/* #780: A CIRCUIT HAS A SIZE ITS DEVICE CAN HOLD. When the longest is longer than ASK_KEEP every circuit drops its oldest pieces, down to four fifths, and what nobody does any more leaves the list of asks. A field held at 400,000 instructions for eight legs found as many new kinds of skill at the end as at the start, as hard, and 0.2% of them were things it had dropped. __DEVMEM: the GB the device reports, passed on by the page; none reported counts as 4. 0: never */\nconst ASK_KEEP=Math.max(0,__tk('__TASK_ASKKEEP',100000*Math.min(32,Math.max(4,+globalThis.__DEVMEM||4)))|0);"),
 ("for(const e of S) if(e.j<0)e.t=new Uint32Array(W);","for(const e of S) if(e.j<0){ askPutR(B.st.e); e.t=aReg.slice(e.r*W,e.r*W+W); }")])
ed('universe.html',[("dpr:1, knobs:KNOBS,","dpr:1, knobs:KNOBS, mem:+navigator.deviceMemory||0,   /* #780: how long a circuit may grow goes by what the device can hold */")])
ed('sim.worker.js',[("  const env = this.buildEnv(d.hash, d.dpr);","  if (+d.mem > 0) globalThis.__DEVMEM = +d.mem;   // #780\n  const env = this.buildEnv(d.hash, d.dpr);")])
