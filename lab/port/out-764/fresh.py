#!/usr/bin/env python3
# #764: HOW MANY ASKS ARE FOR THINGS ALREADY DONE?  python3 fresh.py in.html out.html     (in: yield.py's output, for the counters)
# aC0: how many of the living already did an ask at the moment it was made. fC counts the mastered and the dropped by it: none, 1-3, 4 to the mastering share, that or more.
# TASK_ASKFRESH=1 (design): an ask somebody already did when it was made is taken back at the next look, whoever does it. 0: as before, counters only.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("    if(made)askNews(near,g);","    if(made)askNews(near,g); if(askCame.length>0){ const F=[], X=new Uint8Array(ASK_M>>5); for(const k of askCame) if(X[k>>5]===0){ X[k>>5]=1; F.push(k>>5); } const c2=new Int32Array(Math.max(askHi*32,E)); askCount(near,c2,F); for(const k of askCame)aC0[Bk+k]=Math.min(65535,c2[k]); }")
r("yC.mast++; yE[K]=0;","yC.mast++; yE[K]=0; fC.m[fK(aC0[K],al)]++;")
r("if(!askOn[K]||askMast[K]!==0)continue; ","if(!askOn[K]||askMast[K]!==0)continue; const stale=ASK_FRESH&&aC0[K]>0; if(stale)fC.t++; ")
r("if(c[k]>=ASK_MIN*al&&al>=50){","if(!stale&&c[k]>=ASK_MIN*al&&al>=50){")
r("else if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){","else if(stale||ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){ fC.d[fK(aC0[K],al)]++;")
r("const yE=new","const ASK_FRESH=(__tk('__TASK_ASKFRESH',0)|0)!==0, aC0=new Uint16Array(ASK_ON?ASK_MM:0), fC={m:[0,0,0,0],d:[0,0,0,0],t:0}, fK=(n,al)=>n===0?0:n<4?1:n<ASK_MIN*al?2:3; tEv.f=fC; const yE=new")
open(sys.argv[2],'w').write(s)
