#!/usr/bin/env python3
# #758 (design): WHO SAYS WHAT A SKILL IS WORTH?  python3 worth.py in.html out.html
# TASK_ASKFLAT=1: every skill is worth 1, not its grade (askGr holds what is paid; the line that refuses noise still reads the grade, before an ask is made).
# TASK_ASKRARE=1: within a kind the ablest is the one whose skills are worth most when each is shared by all who do it, as it already is between kinds; read again at every naming of kinds, a copy carrying its parent's figure till then.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("askKy[K]=key; askGr[K]=gr;","askKy[K]=key; askGr[K]=ASK_FLAT?1:gr;")
r("const ASK_KIN=__tk('__TASK_ASKKIN',1)|0,","const ASK_RARE=__tk('__TASK_ASKRARE',0)|0, aVl=new Float64Array(ASK_ON?CAP:0); function askVals(cc){ const W=new Map(), sum=w=>{ let v=W.get(w); if(v!==undefined)return v; v=0; for(let f=0;f<w.length;f++){ let x=w[f]|0; while(x!==0){ const t=x&-x, q=f*32+31-Math.clz32(t); v+=askGr[q]/(cc[q]||1); x^=t; } } W.set(w,v); return v; }; for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null){ const R=aRr[i], w=R.w, D=aRd[i]; let v=sum(w); for(let q=0;q<D.length;q++){ const k=D[q], f=k>>5, g=askGr[k]/(cc[k]||1); v+=f<w.length&&(w[f]>>>(k&31)&1)!==0?-g:g; } aVl[i]=v; } }\nconst ASK_KIN=__tk('__TASK_ASKKIN',1)|0,")
r("kdW[k]=w; }","kdW[k]=w; } if(ASK_RARE>0)askVals(cc);")
r("if(b<0||aSum[i]>aSum[b])b=i; } return b; }   /* lists of who","if(b<0||(ASK_RARE>0?aVl[i]>aVl[b]:aSum[i]>aSum[b]))b=i; } return b; }   /* lists of who")
i=s.index("function askPut(K,key,gr"); s=s[:i]+"const ASK_FLAT=(__tk('__TASK_ASKFLAT',0)|0)!==0; "+s[i:]
r("aProg[i]=q; aKd[i]=aKd[from];","aProg[i]=q; aVl[i]=aVl[from]; aKd[i]=aKd[from];")
r("aProg[i]=q; aKd[i]=aKd[pa];","aProg[i]=q; aVl[i]=aVl[pa]; aKd[i]=aKd[pa];")
r("aSum[w]=aSum[r]; aN[w]=aN[r]; }","aSum[w]=aSum[r]; aN[w]=aN[r]; aVl[w]=aVl[r]; }")
open(sys.argv[2],'w').write(s)
