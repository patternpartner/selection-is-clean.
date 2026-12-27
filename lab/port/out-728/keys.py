# #728: asks kept as keys, circuits without flat copies, room to grow, inputs that open. python3 keys.py in out [room.js: shipped | asknew.js: with inputs that open, F18's]  (in = out-727/x-C.html)
import sys,os
s=open(sys.argv[1]).read(); new=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),sys.argv[3] if len(sys.argv)>3 else 'room.js')).read()
a="const ASK_RG=(__tk('__TASK_ASKRG',4)|0)>1?4:1"; b="if(TASK_OPEN&&__tk('__TASK_ZREFUSE',-1)<0) TASK_ZREFUSE=50;"
assert s.count(a)==1 and s.count(b)==1; s=s[:s.index(a)]+new+s[s.index(b):]
o="aProg[i]=P.world.ask.hx===2?askOpen(P.world.ask)[R[18]]:P.world.ask.hx===1?askUnhex(P.world.ask.t[R[18]]):askU(P.world.ask.t[R[18]],Uint16Array);"
assert s.count(o)==1; s=s.replace(o,"aProg[i]=askOpen(P.world.ask)[R[18]];")
open(sys.argv[2],'w').write(s)
