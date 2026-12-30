#!/usr/bin/env python3
# #761 (design): CAN KINDS BE SELECTED FOR HOW THEY VARY?  python3 two.py in.html out.html
# #707 and #750 let a circuit carry its own copying rates and they drifted: a region descended from one ancestor every few generations, so nothing lived long enough to be judged by them. Since #752 kinds live for legs, and a newborn's kind is chosen by what it earns.
# The test that has to pass first: kinds marked 1 copy as today, kinds marked 0 with TASK_ASKINSN0 new pieces a copy (today's is 3; one piece was 2.5 times poorer for a whole universe, #747). The mark is inherited with the circuit (aTg). Do kinds that vary better take over?
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("function askKid(a){ const p=aProg[a],","const ASK_INSN0=__tk('__TASK_ASKINSN0',-1)|0; let askIN=ASK_INSN; function askKid(a){ askIN=ASK_INSN0>=0&&aTg[a]===0?ASK_INSN0:ASK_INSN; const p=aProg[a],")
r("for(let qn=0;qn<ASK_INSN;qn++)","for(let qn=0;qn<askIN;qn++)")
open(sys.argv[2],'w').write(s)
