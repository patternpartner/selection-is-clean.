# #734: up to sixteen inputs, whole tables. python3 wide.py in out   (in: simd.py applied)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("Math.max(8,Math.min(12,__tk('__TASK_ASKNMAX',12)|0))","Math.max(8,Math.min(16,__tk('__TASK_ASKNMAX',16)|0))"); r("__tk('__TASK_ASKOPENN',200)","__tk('__TASK_ASKOPENN',2000)"); r("askWide(Math.min(12,A.ni|0),true)","askWide(Math.min(16,A.ni|0),true)")
r("const askZN=[0,0,0,0,999,26,56,114,234,473,951,1901,3809];","const askZN=[0,0,0,0,999,26,56,114,234,473,951,1901,3809,7622,15248,30500,61004];")
# the drawing reads what a circuit's blocks already know and runs nothing
r("P.p=aProg[b]; const p=askFlat(P.p),","P.p=aProg[b]; if(P.p.b===undefined)askChunk(P.p); const ks=[]; for(const z of P.p.b)for(let q=0;q<z.a.length;q++)ks.push((z.a[q]>>>0)*2097152+z.b[q]); let kq=0; const p=askFlat(P.p),")
r("w=askOW, seen=new Set(), r=new Uint32Array(ASK_REG*w), hits=","seen=new Set(), hits=")
i=s.index("if(op===1){ for(let k=0;k<w;k++)r[d*w+k]=~(r[s*w+k]&r[t*w+k]); last[d]=q; }"); e="const k=askAt[G].get(aKey(r,d*w,w));"; j=s.index(e,i)+len(e); assert j-i<500
s=s[:i]+"if(op<3)last[d]=q; else if(op===3){ const k=askAt[G].get(ks[kq++]);"+s[j:]
open(sys.argv[2],'w').write(s)
