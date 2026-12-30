#!/usr/bin/env python3
# #769: the tables of who does what are made with room for 131,072 more asks, not to fit: a list that grew by one ask had every one of them made again.  python3 steps.py in.html out.html   the same world
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("const f=((K%ASK_M)>>5)+1; if(f>askHi)askHi=f; }","const f=((K%ASK_M)>>5)+1; if(f>askHi)askHi=Math.min(ASK_M>>5,(f+4095)&~4095); /* #769: with room to spare. To fit, every table of who does what was made again whenever the list grew, which is at every look */ }")
open(sys.argv[2],'w').write(s)
