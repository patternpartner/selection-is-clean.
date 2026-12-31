#!/usr/bin/env python3
# #777: A BLOCK OF A CIRCUIT KEEPS ITS KEYS AS ONE LIST OF NUMBERS.   python3 pack.py in.html out.html
# A block had four small typed arrays (o the instructions, a and b the two halves of the key of each function it puts out, h the asks it meets). Each costs about 380 bytes beside what is in it, and a grown universe has 100,000 blocks: 210 MB, and it is what grows with age.
# a is now the whole keys (hash x 2^21 + rest, as everywhere else) in a plain array, b is gone, h a plain array. The world does not see it.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askBlock(o,e,i,end,go){ const A=askKa, B=askKb, W=askOW","function askBlock(o,e,i,end,go){ const A=[], W=askOW")
r("A[n]=askLh[D]; B[n++]=askLg[D]; }","A.push((askLh[D]>>>0)*2097152+askLg[D]); }")
r("a:A.slice(0,n),b:B.slice(0,n),v:0,h:null}; }","a:A.length>0?A.slice():ASK_NO,v:0,h:null}; }   /* a: the key of each function put out, whole numbers in a plain array: a typed array costs 380 bytes beside what is in it (#777) */")
r("if(go!==true)askPutR(e); let n=0; for(let q=0;q<o.length;q++){","if(go!==true)askPutR(e); for(let q=0;q<o.length;q++){")
r("i:z.i,j:z.j,a:z.a,b:z.b,v:z.v,h:z.h}","i:z.i,j:z.j,a:z.a,v:z.v,h:z.h}")
r("dA=new Int32Array(ASK_ON?4096:0), dB=new Int32Array(ASK_ON?4096:0), dV=","dA=new Float64Array(ASK_ON?4096:0), dV=")
r("dA=new Int32Array(n); dB=new Int32Array(n); dV=","dA=new Float64Array(n); dV=")
r("dA[y]=hi; dB[y]=lo; dV[y]=k+1;","dA[y]=key; dV[y]=k+1;")
r("function askDelta(z,g){ const A=z.a, B=z.b, D=dV.length-1, H=z.h;","function askDelta(z,g){ const A=z.a, D=dV.length-1, H=z.h;")
r("const h=A[q], lo=B[q]; let y=(h^lo)&D, k; while((k=dV[y])!==0&&(dA[y]!==h||dB[y]!==lo))y=(y+1)&D;","const x=A[q], h=x*ASK_K21|0; let y=(h^(x-(h>>>0)*2097152))&D, k; while((k=dV[y])!==0&&dA[y]!==x)y=(y+1)&D;")
r("const o=new Int32Array(z.h.length+w.length); o.set(z.h); o.set(w,z.h.length); z.h=o; }","z.h=z.h.concat(w); }")
r("bs=X.b, A=z.a, B=z.b, H=askKh; let n=0;","bs=X.b, A=z.a, H=[];")
r("const h=A[q], lo=B[q], T=h>>>23; let y=(h^lo)&K, w;","const x=A[q], h=x*ASK_K21|0, T=h>>>23; let y=(h^(x-(h>>>0)*2097152))&K, w;")
r("===(h>>>0)*2097152+lo){ H[n++]=(w&8388607)-1; break; }","===x){ H.push((w&8388607)-1); break; }")
r("z.h=H.slice(0,n); z.v=askVer[g]; return z.h; }","z.h=H.length>0?H.slice():ASK_NO; z.v=askVer[g]; return z.h; }")
r("const askNo={h:0,g:0,w:null};","const ASK_K21=1/2097152, ASK_NO=[];\nconst askNo={h:0,g:0,w:null};")
r("(z.a[q]>>>0)*2097152+z.b[q]","z.a[q]",2); r("(z.a[y]>>>0)*2097152+z.b[y]","z.a[y]")
r("const A=new Int32Array(L), B=new Int32Array(L), V=new Int32Array(L), a=new Int32Array(T), b=new Int32Array(T), K=L-1;","const A=new Float64Array(L), V=new Int32Array(L), a=new Float64Array(T), K=L-1;")
r("{ const h=z.a[q], l=z.b[q]; let y=(h^l)&K; while(V[y]!==0&&(A[y]!==h||B[y]!==l))y=(y+1)&K; if(V[y]===0){ A[y]=h; B[y]=l; a[n]=h; b[n]=l; V[y]=++n; } }","{ const x=z.a[q], h=x*ASK_K21|0; let y=(h^(x-(h>>>0)*2097152))&K; while(V[y]!==0&&A[y]!==x)y=(y+1)&K; if(V[y]===0){ A[y]=a[n]=x; V[y]=++n; } }")
r("key:v=>(a[v]>>>0)*2097152+b[v],at:k=>{ const l=k%2097152, h=((k-l)/2097152)|0; let y=(h^l)&K; while(V[y]!==0&&(A[y]!==h||B[y]!==l))y=(y+1)&K;","key:v=>a[v],at:k=>{ const h=k*ASK_K21|0; let y=(h^(k-(h>>>0)*2097152))&K; while(V[y]!==0&&A[y]!==k)y=(y+1)&K;")
r("askKa=new Int32Array(ASK_BL+8), askKb=new Int32Array(ASK_BL+8), askKh=new Int32Array(ASK_BL+8), askVer=","askVer=")
open(sys.argv[2],'w').write(s)
import re; print('left:',re.findall(r".{30}\bz\.b\[.{20}|.{30}askK[ab]\b.{30}|.{20}askKh.{30}",s))
