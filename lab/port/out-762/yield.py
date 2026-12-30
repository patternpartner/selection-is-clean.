#!/usr/bin/env python3
# #762: WHERE NEW SKILLS ARE LOST.  python3 yield.py in.html out.html   counters only, the same world
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("if(c[k]>=ASK_MIN*al&&al>=50){","if(c[k]>0)yE[K]=Math.max(yE[K],c[k]); if(c[k]>=ASK_MIN*al&&al>=50){ yC.mast++; yE[K]=0;")
r("if(c[k]>0){ askGoneC.push(k);","{ const e=yE[K]; if(e===0)yC.never++; else if(c[k]===0)yC.lost++; else yC.cut++; if(e>0)yC.top[Math.min(9,Math.log2(e)|0)]++; yE[K]=0; } if(c[k]>0){ askGoneC.push(k);")
r("function askGrow(){","const yE=new Uint16Array(ASK_ON?ASK_MM:0), yC={mast:0,never:0,lost:0,cut:0,top:new Array(10).fill(0),kids:0,same:0,up:0,level:0,down:0,upBy:0}; function yKid(i,f,n0,s0){ yC.kids++; if(aProg[i]===aProg[f])yC.same++; const d=aN[i]-n0; if(aSum[i]>s0){ yC.up++; yC.upBy+=d; } else if(aSum[i]===s0)yC.level++; else yC.down++; tEv.y=yC; }\nfunction askGrow(){")
r("else askEval(i,aRr[from]); }","else askEval(i,aRr[from]); yKid(i,from,aN[from],aSum[from]); }"); r("else askEval(i,aRr[pa]); }","else askEval(i,aRr[pa]); yKid(i,pa,aN[pa],aSum[pa]); }")
open(sys.argv[2],'w').write(s)
