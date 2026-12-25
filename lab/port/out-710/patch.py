import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const TASK_ASK=TASK_OPEN?","""/* #710: TASK_ASKHARD=1 - THE WORLD ASKS FOR HARDER THINGS, AND FORGETS WHAT NOBODY CAN DO. Four changes to the circuits, which alone did little and together kept the hardest shared skill climbing on unseen seeds of the model (out-710): an ask is
   admitted only if its grade (the size of the smallest formula we can find for it; read from the function, blind to the program) is above both its parts'; it pays its grade, not its level; one that no tenth of the living has met in ASK_OLD generations
   is dropped; and an instruction (op 5) reads back something the same creature has already put out. Harder asks are the rule here; that creatures keep up with them is the finding. The clock is the living's mean generation, which a save keeps. */
const ASK_HARD=(__tk('__TASK_ASKHARD',0)|0)!==0, ASK_OPS=ASK_HARD?6:5, ASK_OLD=Math.max(1,__tk('__TASK_ASKOLD',60)|0);
const TASK_ASK=TASK_OPEN?""")
r("const askW=new Uint32Array(ASK_M*8),","const askG=new Int16Array(ASK_M), askBorn=new Float64Array(ASK_M), askPG=[], aOu=new Uint32Array(ASK_HARD?(ASK_CAP+1)*8:0); let askNow=0;   /* #710: grade, when asked (mean generation), grades of what was mastered, this run's outputs */\nconst askW=new Uint32Array(ASK_M*8),")
r("const r=aReg; r.fill(0); let sum=0, n=0;","const r=aReg; r.fill(0); let sum=0, n=0, no=0; const pay=ASK_HARD?askG:askL;")
r("else if(op===3){ const k=askAt.get(aKey(r,d)); if(k!==undefined&&!((aCan[b+(k>>5)]>>>(k&31))&1)){ aCan[b+(k>>5)]|=1<<(k&31); sum+=askL[k]; n++; } } }",
  "else if(op===3){ if(ASK_HARD){ for(let k=0;k<8;k++)aOu[no*8+k]=r[d+k]; no++; } const k=askAt.get(aKey(r,d)); if(k!==undefined&&!((aCan[b+(k>>5)]>>>(k&31))&1)){ aCan[b+(k>>5)]|=1<<(k&31); sum+=pay[k]; n++; } }\n    else if(op===5&&no>0){ const o=(no-1-(((x>>8)&15)*16+((x>>12)&15))%no)*8; for(let k=0;k<8;k++)r[d+k]=aOu[o+k]; } }")
r("function aIns(){ return ((aR()*5)|0)","""/* the grade of eight words, as gradeOf reads a paid word: an upper bound on its formula size, the smaller of it and its complement's */
function aSz(w,o,m,neg){ if(m===5){ let x=w[o]; if(neg)x=~x; x>>>=0; return x===0?-1:x===0xFFFFFFFF?-2:taskSz5(x); } const h=1<<(m-6); let eq=true; for(let x=0;x<h;x++) if(w[o+x]!==w[o+h+x]){ eq=false; break; } if(eq)return aSz(w,o,m-1,neg);
  const a=aSz(w,o,m-1,neg), b=aSz(w,o+h,m-1,neg); if(a<0&&b<0)return a===-1?0:1; if(a===-1)return b+4; if(b===-1)return a+5; if(a===-2)return 1+aSz(w,o+h,m-1,!neg); if(b===-2)return 2+aSz(w,o,m-1,!neg); return a+b+4; }
function aGrade(w,o){ return Math.min(aSz(w,o,8,false),aSz(w,o,8,true)); }
function askDrop(k){ askOn[k]=0; askAt.delete(aKey(askW,k*8)); }
function aIns(){ return ((aR()*ASK_OPS)|0)""")
r("v=f===0?((aR()*5)|0)","v=f===0?((aR()*ASK_OPS)|0)")
r("askW.set(aTmp,k*8); askL[k]=lev;","askW.set(aTmp,k*8); askL[k]=lev; askG[k]=gr; askBorn[k]=askNow;")
r("function askAdd(o,lev){ const key=aKey(aTmp,0); if(askKnown.has(key))return false;","function askAdd(o,lev,over){ const key=aKey(aTmp,0); if(askKnown.has(key))return false; ")
r("if(z||f)return false; let k=-1;","if(z||f)return false; let gr=0; if(ASK_HARD){ gr=aGrade(aTmp,0); if(gr<=over)return false; } let k=-1;")
r("let open=0; for(let k=0;k<ASK_M;k++){ if(!askOn[k])continue;","let open=0, dropped=false; if(ASK_HARD){ askNow=0; for(let i=0;i<N;i++) if(palive[i])askNow+=aGen[i]; askNow/=Math.max(1,al); } for(let k=0;k<ASK_M;k++){ if(!askOn[k])continue;")
r("askPL.push(askL[k]); if(askL[k]>askTop)askTop=askL[k]; }","askPL.push(askL[k]); askPG.push(askG[k]); if(askL[k]>askTop)askTop=askL[k]; } else if(ASK_HARD&&askMast[k]===0&&askNow-askBorn[k]>ASK_OLD){ askDrop(k); dropped=true; continue; }")
r("let made=false; const m=askPW.length; for(let t=0;t<400&&","let made=dropped; const m=askPW.length; for(let t=0;t<(ASK_HARD?6000:400)&&")
r("if(askAdd(0,1+Math.max(la,lb)))","if(askAdd(0,1+Math.max(la,lb),ASK_HARD?Math.max(a<8?0:askPG[a-8],b<8?0:askPG[b-8]):0))")
r("E.aBest=best>=0?aN[best]:0; }","E.aBest=best>=0?aN[best]:0; if(ASK_HARD){ let h=0; for(let k=0;k<ASK_M;k++) if(askOn[k]&&c[k]>=0.1*al&&askG[k]>h)h=askG[k]; E.aHard=h; } }")
r("pl:askPL.slice(),t}; }","pl:askPL.slice(),t,...(ASK_HARD?{b:Array.from(askBorn,x=>Math.round(x*10)/10)}:{})}; }")
r("askPW.length=0; askPL.length=0;","askPW.length=0; askPL.length=0; askPG.length=0;")
r("askPW.push(x); askPL.push(A.pl[q]|0);","askPW.push(x); askPL.push(A.pl[q]|0); askPG.push(ASK_HARD?aGrade(x,0):0);")
r("for(let k=0;k<ASK_M;k++) if(askOn[k]){ const y=aKey(askW,k*8); askAt.set(y,k); askKnown.add(y); }","for(let k=0;k<ASK_M;k++) if(askOn[k]){ if(ASK_HARD&&!Array.isArray(A.b)&&askMast[k]===0){ askOn[k]=0; continue; } const y=aKey(askW,k*8); askAt.set(y,k); askKnown.add(y); if(ASK_HARD){ askG[k]=aGrade(askW,k*8); askBorn[k]=A.b?+A.b[k]||0:0; } }   /* #710: a save from before it: the unmet asks go, what is mastered stays and pays its grade */")
# the drawing
r("last=[-1,-1,-1,-1], seen=new Set(), r=new Uint32Array(32), hot=[];","last=[-1,-1,-1,-1], seen=new Set(), r=new Uint32Array(32), hot=[], big=[], ou=[], back=x=>ou[ou.length-1-(((x>>8)&15)*16+((x>>12)&15))%ou.length];")
r("op===3?[last[d]]:[], e=xy(q);","op===3?[last[d]]:op===5&&ou.length>0?[back(x).q]:[], e=xy(q);")
r("else if(op===3){ const k=askAt.get(aKey(r,d*8)); if(k!==undefined&&!seen.has(k)){ seen.add(k); hot.push(q); } } }","else if(op===3){ if(ASK_HARD)ou.push({q,w:r.slice(d*8,d*8+8)}); const k=askAt.get(aKey(r,d*8)); if(k!==undefined&&!seen.has(k)){ seen.add(k); hot.push(q); big.push(ASK_HARD?0.3+Math.sqrt(askG[k]/234):0.42); } } else if(op===5&&ou.length>0){ r.set(back(x).w,d*8); last[d]=q; } }")
r("'rgba(150,110,80,0.5)'];","'rgba(150,110,80,0.5)'];")
r("(p[q]&15)===o)","((p[q]&15)===5?2:(p[q]&15))===o)")
r("for(const q of hot){ const a=xy(q); g.moveTo(a[0]+u*0.42,a[1]); g.arc(a[0],a[1],u*0.42,0,6.283); }","hot.forEach((q,z)=>{ const a=xy(q), v=u*big[z]; g.moveTo(a[0]+v,a[1]); g.arc(a[0],a[1],v,0,6.283); });")
open(sys.argv[2],'w').write(s)
