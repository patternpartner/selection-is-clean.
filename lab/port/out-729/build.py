# #729: python3 build.py in(out-727/x-C = out-728/x-A.html) outA outB   the engine with circ.js; B: 16 words, 0.3 errors a copy, asks under a quarter of noise, every new instruction with its OUT, 1,024 places kept open, the ablest of 200 a parent, 65,504 places a region [NMAX: inputs a circuit may open, both arms]
import sys,os,subprocess
H=os.path.dirname(os.path.abspath(__file__)); i,a,b=sys.argv[1:4]; nm=sys.argv[4] if len(sys.argv)>4 else '8'
subprocess.check_call(['python3',H+'/../out-728/keys.py',i,a,H+'/circ.js']); s=open(a).read()
def r(x,y,n=1):
    global s; assert s.count(x)==n,(s.count(x),x[:80]); s=s.replace(x,y)
# the drawing of a circuit works with as many words and inputs as the circuit
r("last=[-1,-1,-1,-1], seen=new Set(), r=new Uint32Array(32), hot=[];","last=Array(ASK_REG).fill(-1), w=askOW, seen=new Set(), r=new Uint32Array(ASK_REG*w), hot=[];")
r("d=(x>>4)&3, s=(x>>8)&3, t=(x>>12)&3, from=","d=(x>>4)&ARM, s=(x>>8)&ARM, t=(x>>12)&ARM, from=")
r("for(let k=0;k<8;k++)r[d*8+k]=~(r[s*8+k]&r[t*8+k]); last[d]=q;","for(let k=0;k<w;k++)r[d*w+k]=~(r[s*w+k]&r[t*w+k]); last[d]=q;")
r("const v=((x>>8)&7)*8; for(let k=0;k<8;k++)r[d*8+k]=aIn[v+k];","const v=((x>>8)&15)%askNI*w; for(let k=0;k<w;k++)r[d*w+k]=aIn[v+k];")
r("for(let k=0;k<8;k++)r[d*8+k]=r[s*8+k];","for(let k=0;k<w;k++)r[d*w+k]=r[s*w+k];"); r("askAt[G].get(aKey(r,d*8))","askAt[G].get(aKey(r,d*w,w))")
r("__tk('__TASK_ASKNMAX',8)","__tk('__TASK_ASKNMAX',%s)"%nm); open(a,'w').write(s)
r("__tk('__TASK_ASKREG',4)","__tk('__TASK_ASKREG',16)",s.count("__tk('__TASK_ASKREG',4)")); r("__tk('__TASK_ASKERR',0)","__tk('__TASK_ASKERR',.3)"); r("__tk('__TASK_ASKNOISE',2)","__tk('__TASK_ASKNOISE',4)"); 
for k,x,y in (('PAIR',500,1000),('OPEN',256,1024),('SEX',60,200),('LIST',32768,65504)): r("__tk('__TASK_ASK%s',%d)"%(k,x),"__tk('__TASK_ASK%s',%d)"%(k,y),s.count("__tk('__TASK_ASK%s',%d)"%(k,x)))
open(b,'w').write(s)
