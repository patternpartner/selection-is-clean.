#!/usr/bin/env python3
# #750: HOW A CIRCUIT IS CHANGED WHEN COPIED IS INHERITED TOO (TASK_ASKEVO=1; 0 is the engine as it was, bit for bit).  python3 evo.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("const ASK_INSN=Math.max(1,__tk('__TASK_ASKINSN',3)|0); function askMut(p){ let L=null,",
"""/* #750: TASK_ASKEVO=1 - THE RATES OF COPYING ARE INHERITED. Eight numbers beside each circuit: how many new pieces go into a copy, how often a piece is a skill and its output together, how often it reads a bare input, how often a place is lost or a run doubled, errors a copy, how often there is a second parent, how far from the end new pieces go.
   A child has its parent's, each changed one time in four by about a fifth, and is itself made by its own: rates that make able children are carried by able children. They were constants set by hand (#718 to #747). A change is made first and used at once, as in evolution strategies */
const ASK_EVO=ASK_ON&&(__tk('__TASK_ASKEVO',0)|0)!==0, EVK=8, evR=new Float32Array(ASK_EVO?CAP*EVK:0), ev0=Float32Array.from([(__tk('__TASK_ASKINSN',3)|0)*ASK_INS,ASK_PAIR,ASK_PIN,ASK_DEL,ASK_DUP,ASK_ERR,__tk('__TASK_ASKMERGE',.5),ASK_TAIL]), evHi=[__tk('__TASK_ASKEVON',12),1,1,1,1,10,1,1000], evLo=[.05,.01,.001,.001,.001,.003,.01,1], evC=new Float32Array(EVK); let evOn=false; if(ASK_EVO)for(let i=0;i<CAP;i++)evR.set(ev0,i*EVK);
function evKid(a){ for(let k=0;k<EVK;k++){ let v=evR[a*EVK+k]; if(aR()<.25)v*=Math.exp(.2*(aR()+aR()+aR()+aR()+aR()+aR()-3)*1.414); evC[k]=Math.min(evHi[k],Math.max(evLo[k],v)); } evOn=true; }
const ASK_INSN=Math.max(1,__tk('__TASK_ASKINSN',3)|0); function askMut(p){ if(evOn){ evOn=false; return askMutE(p); } let L=null,""")
i=s.index("function askMut(p){ if(evOn)"); j=s.index("let __askB=0, askNb=0; function askBirth",i); body=s[i:j]
b=body.replace("function askMut(p){ if(evOn){ evOn=false; return askMutE(p); }","function askMutE(p){ const evN=Math.floor(evC[0])+(aR()<evC[0]%1?1:0), evT=evC[7]|0;")
def q(a,c,n=1):
    global b; assert b.count(a)==n,(b.count(a),a); b=b.replace(a,c)
q("lq=ASK_ERR>0&&ASK_ERR<ASK_MU*p.length?Math.log(1-ASK_ERR/p.length):ASK_LQ","lq=Math.log(1-Math.min(ASK_MU,evC[5]/Math.max(1,p.length)))")
q("for(let qn=0;qn<ASK_INSN;qn++)if(aR()<ASK_INS&&p.length<ASK_CAP)","for(let qn=0;qn<evN;qn++)if(p.length<ASK_CAP)")
q("ASK_PAIR>0&&aR()<ASK_PAIR","aR()<evC[1]"); q("ASK_PIN>0&&aR()<ASK_PIN","aR()<evC[2]"); q("aR()<ASK_DEL","aR()<evC[3]"); q("aR()<ASK_DUP","aR()<evC[4]"); q("askSpot(e)","askSpotE(e,evT)",2)
s=s[:j]+"function askSpotE(n,t){ return n>t?n-((aR()*(t+1))|0):(aR()*(n+1))|0; }\n"+b+s[j:]
r("function askKid(a){ const p=aProg[a], s=askSec; askSec=-1; if(ASK_MERGE<=0||s<0||aProg[s]===null||aR()>=ASK_MERGE)","function askKid(a){ const p=aProg[a], s=askSec; askSec=-1; if(ASK_EVO)evKid(a); if(ASK_MERGE<=0||s<0||aProg[s]===null||aR()>=(ASK_EVO?evC[6]:ASK_MERGE))")
r("const q=askKid(from); aProg[i]=q;","const q=askKid(from); aProg[i]=q; if(ASK_EVO)evR.set(evC,i*EVK);")
r("const q=askKid(pa); aProg[i]=q;","const q=askKid(pa); aProg[i]=q; if(ASK_EVO)evR.set(evC,i*EVK);")
r("function askMove(w,r){","function askMove(w,r){ if(ASK_EVO)evR.copyWithin(w*EVK,r*EVK,r*EVK+EVK);")
r("else aProg[i]=ASK_F0; askEval(i); return; }","else aProg[i]=ASK_F0; if(ASK_EVO)evR.set(ev0,i*EVK); askEval(i); return; }")
open(sys.argv[2],'w').write(s)
