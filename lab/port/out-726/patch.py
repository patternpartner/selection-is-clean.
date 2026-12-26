# #726: a skill counts by what it makes, and twice the new instructions. python3 patch.py in.html out.html   (in = #725's x-B)
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("__tk('__TASK_ASKINS',400)","__tk('__TASK_ASKINS',800)")
r("const ASK_OLD=Math.max(0,","""/* #726: TASK_ASKPAYG=1 - A SKILL COUNTS BY WHAT IT MAKES: a circuit's parent is the most able asker, and able used to be the sum of its skills' levels, how many asks each was built through. It is now the sum of their grades, the size of the formula each needs (gradeOf's ruler, the one
   asks are picked by). askGr holds it; not saved, taken again from the asks at a load. 0: by level */
const ASK_PAYG=(__tk('__TASK_ASKPAYG',1)|0)!==0, askGr=new Int16Array(ASK_MM), askPay=ASK_PAYG?askGr:askL;
function askGrade(w,o){ for(let x=0;x<8;x++)askGw[x]=w[o+x]; return Math.max(1,Math.min(askSz(0,8,false),askSz(0,8,true))); }
const ASK_OLD=Math.max(0,""")
r("sum+=askL[lb+k]; n++;","sum+=askPay[lb+k]; n++;")
r("askL[B+k]=lev; askOn[B+k]=1;","askL[B+k]=lev; askGr[B+k]=askGrade(aTmp,0); askOn[B+k]=1;")
r("askLv[g].set(y,askL[K]); } }","askLv[g].set(y,askL[K]); askGr[K]=askGrade(askW,K*8); } }")
open(sys.argv[2],'w').write(s)
