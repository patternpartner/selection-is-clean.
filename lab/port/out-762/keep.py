#!/usr/bin/env python3
# #762 (design): AN ASK SOMEBODY MEETS IS NOT DROPPED WHILE THEY DO.  python3 keep.py in.html out.html
# TASK_ASKOLDH=n: an ask that at least one creature does is dropped after n looks, not after TASK_ASKOLD (4), and past those four it takes no open place from a new ask. 0: as before.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("else if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){","else if(ASK_OLDH>0&&c[k]>0&&askLook-askBorn[K]>ASK_OLD&&askLook-askBorn[K]<=ASK_OLDH){ } else if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){")
r("function askGrow(){","const ASK_OLDH=__tk('__TASK_ASKOLDH',0)|0; function askGrow(){")
open(sys.argv[2],'w').write(s)
