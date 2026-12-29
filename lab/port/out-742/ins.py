#!/usr/bin/env python3
# #742 (design): more than one insertion a copy (TASK_ASKINS over 1000). At 1000 or under the draws are as before.  python3 ins.py in.html out.html
import sys
s=open(sys.argv[1]).read(); a="if(aR()<ASK_INS&&p.length<ASK_CAP){"; assert s.count(a)==1
s=s.replace(a,"for(let I=ASK_INS;I>0&&(I>=1||aR()<I)&&e<ASK_CAP;I--){"); open(sys.argv[2],'w').write(s)
