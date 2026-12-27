# #734 design: more than twelve inputs, whole tables. python3 wide.py in out NMAX
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("Math.max(8,Math.min(12,__tk('__TASK_ASKNMAX',12)|0))","Math.max(8,Math.min(16,__tk('__TASK_ASKNMAX',%s)|0))"%sys.argv[3]); r("askWide(Math.min(12,A.ni|0),true)","askWide(Math.min(16,A.ni|0),true)")
r("const askZN=[0,0,0,0,999,26,56,114,234,473,951,1901,3809];","const askZN=[0,0,0,0,999,26,56,114,234,473,951,1901,3809,7622,15248,30500,61004];")
open(sys.argv[2],'w').write(s)
