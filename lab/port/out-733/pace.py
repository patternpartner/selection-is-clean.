# #733: circuits passed on sixteen times a birth, copied with a tenth of the errors, and room for it.  python3 pace.py in.html out.html [PACE ERR]
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("ASK_M=Math.min(65504,","ASK_M=Math.min(262112,"); r("__tk('__TASK_ASKLIST',65504)","__tk('__TASK_ASKLIST',262112)"); r("__tk('__TASK_ASKCAP',250000)","__tk('__TASK_ASKCAP',1000000)")
r("askHv[g]=new Uint16Array(n);","askHv[g]=new Int32Array(n);"); r("askKh=new Uint16Array(ASK_BL+8)","askKh=new Int32Array(ASK_BL+8)"); r("aN=new Uint16Array(ASK_ON?CAP:0)","aN=new Uint32Array(ASK_ON?CAP:0)")
r("askHv=askEach(()=>new Uint16Array(1<<askHb0))","askHv=askEach(()=>new Int32Array(1<<askHb0))")
if len(sys.argv)>3: r("__tk('__TASK_ASKPACE',8)","__tk('__TASK_ASKPACE',%s)"%sys.argv[3]); r("__tk('__TASK_ASKERR',.3)","__tk('__TASK_ASKERR',%s)"%sys.argv[4])
open(sys.argv[2],'w').write(s)
