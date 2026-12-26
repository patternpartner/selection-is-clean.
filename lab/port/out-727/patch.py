# #727: a creature learns: circuits have more generations than bodies. python3 patch.py in.html out.html   (in = out-726/x-C)
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("ASK_EV=Math.max(10,__tk('__TASK_ASKEV',200)|0),","ASK_PACE=Math.max(1,__tk('__TASK_ASKPACE',4)), ASK_EV=Math.max(10,(__tk('__TASK_ASKEV',200)/ASK_PACE)|0),")
r("const rAll=new Int32Array(ASK_ON?CAP:0);","""/* #727: TASK_ASKPACE=p - A CREATURE LEARNS. A circuit used to change hands only at a birth, some 35 generations in twenty minutes, for under one part in a hundred of a tick. Now for every birth p-1 of the living, drawn at random, give up their own circuit for one learnt from the most able of
   TASK_ASKSEX askers of their region, copied with the same errors as at a birth; and the lists are looked at p times as often. The same evolution, p times the pace. 1: at births only. The world of words does not see it. */
let askDebt=0; function askTeach(b,m){ if(ASK_PACE<=1||m<1)return; askDebt+=b*(ASK_PACE-1); for(;askDebt>=1;askDebt--){ let i=-1; for(let t=0;t<20&&i<0;t++){ const x=(aR()*N)|0; if(palive[x]&&aProg[x]!==null)i=x; } if(i<0)continue; askDonG=ASK_RG>1&&askCut!==null?aRg[i]:-1; const pa=askPick(m); askDonG=-1; if(pa<0||pa===i||aProg[pa]===null)continue;
  aGen[i]=aGen[pa]+1; const q=askMut(aProg[pa]); aProg[i]=q; if(q===aProg[pa]){ aCan.copyWithin(i*ASK_FW,pa*ASK_FW,pa*ASK_FW+ASK_FW); aSum[i]=aSum[pa]; aN[i]=aN[pa]; } else askEval(i); } }
const rAll=new Int32Array(ASK_ON?CAP:0);""")
r("try{ replBirth(i); }finally{ genome=g0; askDon=-1; askDonG=-1; } }","const n0=ASK_ON?__askB:0; try{ replBirth(i); }finally{ genome=g0; askDon=-1; askDonG=-1; } if(ASK_ON&&__askB>n0)askNb+=__askB-n0; } if(ASK_ON&&askNb>0){ const b=askNb; askNb=0; askTeach(b,m0); }")
r("function askBirth(i,pa){ ","let __askB=0, askNb=0; function askBirth(i,pa){ __askB++; ")
open(sys.argv[2],'w').write(s)
