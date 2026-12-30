#!/usr/bin/env python3
# #768: A LEARNER TRIES SEVERAL THINGS AND KEEPS THE BEST.  python3 play.py in.html out.html    TASK_ASKPLAY=n: a circuit passed on between the living is made n times, each with its own errors and new pieces, and the learner keeps the one that is worth most (1: as it was, no draw changed)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("aGen[i]=aGen[pa]+1; const q=askKid(pa); aProg[i]=q; aKd[i]=aKd[pa]; aTg[i]=aTg[pa]; if(q===aProg[pa])askCopy(i,pa); else askEval(i,aRr[pa]); } }",
  "aGen[i]=aGen[pa]+1; const sec=askSec; let q=askKid(pa); aProg[i]=q; aKd[i]=aKd[pa]; aTg[i]=aTg[pa]; if(q===aProg[pa])askCopy(i,pa); else askEval(i,aRr[pa]); if(ASK_PLAY>1){ let v=aSum[i], z=q; for(let t=1;t<ASK_PLAY;t++){ askSec=sec; const c=askKid(pa); if(c===aProg[pa])continue; aProg[i]=c; askEval(i,aRr[pa]); z=c; if(aSum[i]>v){ v=aSum[i]; q=c; } } if(z!==q){ aProg[i]=q; if(q===aProg[pa])askCopy(i,pa); else askEval(i,aRr[pa]); } } } }\nconst ASK_PLAY=Math.max(1,__tk('__TASK_ASKPLAY',1)|0);")
open(sys.argv[2],'w').write(s)
