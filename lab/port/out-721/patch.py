# #721: growth at the tip. python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("__tk('__TASK_ASKMU',.8)","__tk('__TASK_ASKMU',.08)"); r("__tk('__TASK_ASKINS',400)","__tk('__TASK_ASKINS',950)"); r("__tk('__TASK_ASKDEL',100)","__tk('__TASK_ASKDEL',20)")
r("__tk('__TASK_ASKDUP',200)","__tk('__TASK_ASKDUP',0)"); r("__tk('__TASK_ASKSEX',20)","__tk('__TASK_ASKSEX',60)"); r("__tk('__TASK_ASKTAIL',60)","__tk('__TASK_ASKTAIL',20)")
r("function askSpot(n)","const ASK_INSN=Math.max(1,__tk('__TASK_ASKINSN',2)|0);   /* #721: TASK_ASKINSN - chances of a new instruction at each birth */\nfunction askSpot(n)")
r("  if(aR()<ASK_INS&&p.length<ASK_CAP){ if(a===null)a=Array.from(p); a.splice(askSpot(a.length),0,aIns()); }","  for(let z=0;z<ASK_INSN;z++) if(aR()<ASK_INS&&(a===null?p:a).length<ASK_CAP){ if(a===null)a=Array.from(p); a.splice(askSpot(a.length),0,aIns()); }")
open(sys.argv[2],'w').write(s)
