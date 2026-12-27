#!/usr/bin/env python3
# #734: a reload drops a block's registers as it goes, by askThin's own rule, and not at the first look. python3 lean.py xB.html xC.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("out.push(k); i=k.j; f=q; } P.raw=null; return P.b=out; }","out.push(k); { const n=out.length-2; if(n>=0){ const z=out[n]; z.x=null; if((n&7)!==0)z.e=null; } } i=k.j; f=q; } P.raw=null; return P.b=out; }   /* the registers of a block are dropped as soon as the next has been run, as askThin would (#734: at sixteen inputs they were 128 KB a block, all at once, and a reload took two gigabytes more) */ ")
open(sys.argv[2],'w').write(s)
