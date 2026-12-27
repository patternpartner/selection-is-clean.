# #733: THE COPYING IS SPREAD OVER THE TICKS BETWEEN BIRTHS.  python3 drip.py in out   (TASK_ASKDRIP: ticks a burst is spread over, 0 the old way)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("askDebt+=b*(ASK_PACE-1); for(;askDebt>=1;askDebt--){","askDebt+=b*(ASK_PACE-1); if(ASK_DRIP>0){ askQuo=askDebt/ASK_DRIP; return; } askCopies(askDebt|0,m); }\nfunction askCopies(k,m){ for(askDebt-=k;k>0;k--){")
r("let askDebt=0; function askTeach","""/* #733: A FULL UNIVERSE BEARS EVERY 45TH TICK (its free slots come from compact()), 150 at once, and the copies that go with births were all made then: a thousand and more between two looks at the lists, and none in the looks after. They are owed now and made a few a tick, so what one look asks for can be learned before the next */
const ASK_DRIP=Math.max(0,__tk('__TASK_ASKDRIP',45)); let askQuo=0, askFrac=0; function askDrip(){ if(ASK_DRIP<=0||askDebt<1)return; askFrac+=Math.min(askDebt,askQuo); const k=Math.min(askFrac|0,askDebt|0); if(k<1)return; askFrac-=k; for(let q=0;q<N;q++)rAll[q]=q; askCopies(k,N); }
let askDebt=0; function askTeach""")
r("if(ASK_ON&&tick%ASK_EV===0)askGrow();","if(ASK_ON)askDrip(); if(ASK_ON&&tick%ASK_EV===0)askGrow();")
open(sys.argv[2],'w').write(s)
