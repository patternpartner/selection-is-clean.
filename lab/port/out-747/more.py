# #747 (on merge.py): MORE THAN ONE NEW PIECE A BIRTH.  python3 more.py in.html out.html     TASK_ASKINSN=n tries of an insertion a copy (1: as it was; default 3)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("  if(aR()<ASK_INS&&p.length<ASK_CAP){","  for(let qn=0;qn<ASK_INSN;qn++)if(aR()<ASK_INS&&p.length<ASK_CAP){")
r("function askMut(p){","const ASK_INSN=Math.max(1,__tk('__TASK_ASKINSN',3)|0); function askMut(p){")
open(sys.argv[2],'w').write(s)
