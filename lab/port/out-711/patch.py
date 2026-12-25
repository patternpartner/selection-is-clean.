import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("function aR(){ askS=","""/* #711: TASK_ASKSEED - THE CIRCUITS' GERMLINE. A universe that dies out is sown again from its genome, but its new creatures used to begin from the founder's four instructions: 180 generations of circuit gone in a minute (#710's field, during a law trial).
   A creature with no parent now starts from the most able circuit of the last look (askGrow, every ASK_EV ticks). TASK_ASKSEED=0 is the old way. The world of words does not see it. */
const ASK_SEED=(__tk('__TASK_ASKSEED',1)|0)!==0; let askSeed=null, askSeedG=0;
function aR(){ askS=""")
r("if(from<0){ aProg[i]=ASK_F0; askEval(i); return; }","if(from<0){ if(askSeed!==null){ aProg[i]=askSeed; aGen[i]=askSeedG+1; } else aProg[i]=ASK_F0; askEval(i); return; }")
r("  const E=tEv; E.aMast=askN;","  if(ASK_SEED&&al>=50&&best>=0&&aN[best]>0){ askSeed=aProg[best]; askSeedG=aGen[best]; }\n  const E=tEv; E.aMast=askN;")
open(sys.argv[2],'w').write(s)
