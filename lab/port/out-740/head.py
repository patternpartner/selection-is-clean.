#!/usr/bin/env python3
# #741: the organisms' heads differ. python3 head.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const xy=q=>{ const a=q*2.399963, r=u*Math.sqrt(q+0.5);","""const turn=2.399963+Math.max(-0.06,Math.min(0.06,1.2*(aN[b]/n-0.21)));   /* #741: past a few thousand instructions every head looked the same. The angle from one seed to the next is now the organism's own: the golden angle, and a little more or less by how many asked-for things it does an instruction, which is inherited, differs between kinds and creeps up as they evolve; over 1,400 seeds a thousandth of it is a different flower */
      const xy=q=>{ const a=q*turn, r=u*Math.sqrt(q+0.5);""")
open(sys.argv[2],'w').write(s)
