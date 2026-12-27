# design: TASK_ASKINSN=k - k chances of new parts a copy, not one.  python3 ins.py in out
import sys
s=open(sys.argv[1]).read()
a="  if(aR()<ASK_INS&&p.length<ASK_CAP){"; assert s.count(a)==1
s=s.replace(a,"  for(let iq=0;iq<ASK_INSN;iq++)if(aR()<ASK_INS&&p.length<ASK_CAP){")
b="const ASK_LQ="; assert s.count(b)==1
s=s.replace(b,"const ASK_INSN=Math.max(1,__tk('__TASK_ASKINSN',1)|0); "+b)
open(sys.argv[2],'w').write(s)
