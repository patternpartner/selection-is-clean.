# #725: an ask nobody meets is dropped; a look's asks come from the ends of a pool of creatures. python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("__tk('__TASK_ASKOPEN',1024)","__tk('__TASK_ASKOPEN',256)"); r("__tk('__TASK_ASKNEARK',4)","__tk('__TASK_ASKNEARK',8)")
r("const ASK_TAIL=Math.max(0,","""/* #725: TASK_ASKOLD=n - AN ASK NOBODY MEETS IS DROPPED after n looks (ASK_EV ticks each) and forgotten, so that it may be asked again. An ask is one step from the living when it is made; the ends of the circuits move on, and unmet asks stayed for good, holding the open places out of
   anybody's reach, so that new asks came only as fast as old ones were mastered and growth slowed. askBorn is the look an ask was made in; it and the count of looks are saved. TASK_ASKPOOL=c - a look's asks come from the ends of c creatures of the region, each run once, in place of a creature run
   for every try (0). TASK_ASKOLD=0 TASK_ASKPOOL=0 TASK_ASKOPEN=1024 TASK_ASKNEARK=4 restores */
const ASK_OLD=Math.max(0,__tk('__TASK_ASKOLD',4)|0), ASK_POOL=Math.max(0,__tk('__TASK_ASKPOOL',64)|0), askBorn=new Int32Array(ASK_MM); let askLook=0;
const ASK_TAIL=Math.max(0,""")
r("askOn[B+k]=1; askMast[B+k]=0; askAt[g].set(key,k);","askOn[B+k]=1; askMast[B+k]=0; askBorn[B+k]=askLook; askAt[g].set(key,k);")
# the pool: one run of a circuit leaves the registers and levels after each of its last places
r("const askNl=[0,0,0,0]; function askNear(L,g){ const i=","""const ASK_PS=Math.max(1,ASK_TAIL), askPr=new Uint32Array(ASK_POOL*ASK_PS*32), askPl=new Int32Array(ASK_POOL*ASK_PS*4), askPn=new Int32Array(ASK_POOL); let askPc=0;
function askFill(L,g){ askPc=0; if(L.length===0)return; for(let z=0;z<ASK_POOL;z++){ const p=aProg[L[(aR()*L.length)|0]]; if(p===null||p.length<1)continue; const n=ASK_NTIP?Math.min(ASK_PS,p.length):0; if(n<1)continue; askRun(p,p.length-1,askLv[g],p.length-n,askPc); askPn[askPc++]=n; } }
function askRun(p,e,lv,rec,z){ const r=aReg, l=askNl; r.fill(0); l[0]=l[1]=l[2]=l[3]=0;
  for(let q=0;q<=e;q++){ const x=p[q], op=x&15, D=(x>>4)&3, d=D*8, S=(x>>8)&3, s=S*8; if(op===1){ const T=(x>>12)&3, t=T*8; for(let k=0;k<8;k++)r[d+k]=~(r[s+k]&r[t+k]); const v=lv.get(aKey(r,d)); l[D]=v!==undefined?v:Math.max(l[S],l[T]); } else if(op===0){ const f=((x>>8)&7)*8; for(let k=0;k<8;k++)r[d+k]=aIn[f+k]; l[D]=0; } else if(op===2){ for(let k=0;k<8;k++)r[d+k]=r[s+k]; l[D]=l[S]; }
    if(q>=rec){ const o=z*ASK_PS+q-rec; askPr.set(r,o*32); for(let k=0;k<4;k++)askPl[o*4+k]=l[k]; } } }
function askPooled(){ if(askPc===0)return -1; const z=(aR()*askPc)|0, o=z*ASK_PS+((aR()*askPn[z])|0), u=(aR()*4)|0, w=(aR()*4)|0; if(u===w)return -1; for(let k=0;k<8;k++)aTmp[k]=~(askPr[o*32+u*8+k]&askPr[o*32+w*8+k]); return 1+Math.max(askPl[o*4+u],askPl[o*4+w]); }
const askNl=[0,0,0,0]; function askNear(L,g){ if(ASK_POOL>0&&ASK_NTIP)return askPooled(); const i=""")
i=s.index("(aR()*p.length)|0, r=aReg, l=askNl, lv=askLv[g]; r.fill(0);"); j=s.index("  const u=(aR()*4)|0, w=(aR()*4)|0; if(u===w)return -1; for(let k=0;k<8;k++)aTmp[k]=~(r[u*8+k]",i)
s=s[:i]+"(aR()*p.length)|0, r=aReg, l=askNl; askRun(p,e,askLv[g],e+1,0);\n"+s[j:]
r("let H=0, L=0, S=0, D=0, tot=0, most=0; const uni=","askLook++; let H=0, L=0, S=0, D=0, tot=0, most=0, out=0; const uni=")
r("if(askL[K]>askTop)askTop=askL[K]; } if(askMast[K]===0)open++; }\n    let made=false;","if(askL[K]>askTop)askTop=askL[K]; } if(askMast[K]===0){ if(ASK_OLD>0&&askLook-askBorn[K]>ASK_OLD){ const y=aKey(askW,K*8); askOn[K]=0; askAt[g].delete(y); askKnown[g].delete(y); askLv[g].delete(y); askDirty[g]=true; out++; } else open++; } }\n    let made=out>0; out=0;")
r("near.push(i);\n    for(let t=0;t<400","near.push(i); if(ASK_NEAR&&ASK_POOL>0&&open<ASK_OPEN)askFill(near,g);\n    for(let t=0;t<400")
r("m:Array.from(cut(askMast,1)),","m:Array.from(cut(askMast,1)),b:Array.from(cut(askBorn,1)),lk:askLook,")
r("askTop=A.top|0;\n","askTop=A.top|0; askLook=A.lk|0; askBorn.fill(askLook);\n")
r("askMast[K]=A.m[q]|0; }","askMast[K]=A.m[q]|0; if(Array.isArray(A.b))askBorn[K]=A.b[q]|0; }")
open(sys.argv[2],'w').write(s)
