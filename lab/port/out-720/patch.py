# #720: a region's list of asks four times as long (512 -> 2,048 places). python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("ASK_M=512,","ASK_M=Math.max(64,(__tk('__TASK_ASKLIST',2048)|0)&~31),   /* #720: half the places are for asks nobody meets yet, the rest are all a creature can be good at: 512 was a ceiling on the organism */")
r("ASK_FW=16,","ASK_FW=ASK_M>>5,")
r("if(w.length!==(deal?ASK_M*8:askW.length))return;","const om=A.on.length/(deal?1:ASK_RG); if(w.length!==A.on.length*8||om!==(om|0)||om>ASK_M)return;")
r("if(!deal){ askW.set(w); for(let k=0;k<ASK_MM;k++){ askL[k]=A.l[k]|0; askOn[k]=A.on[k]|0; askMast[k]=A.m[k]|0; }",
  "if(!deal){ askOn.fill(0); for(let g=0;g<ASK_RG;g++)for(let k=0;k<om;k++){ const K=g*ASK_M+k, q=g*om+k; askW.set(w.subarray(q*8,q*8+8),K*8); askL[K]=A.l[q]|0; askOn[K]=A.on[q]|0; askMast[K]=A.m[q]|0; }   /* a shorter list from an older save opens into the front of this one */")
r("else { askOn.fill(0); for(let k=0;k<ASK_M;k++) if(A.on[k]){","else { askOn.fill(0); for(let k=0;k<om;k++) if(A.on[k]){")
# asks one step from the living
r("askPL=askEach(()=>[]);","askPL=askEach(()=>[]), askLv=askEach(()=>new Map()), ASK_NEAR=(__tk('__TASK_ASKNEAR',1)|0)!==0;")
r("askAt[g].set(key,k); kn.add(key); return true; }","askAt[g].set(key,k); askLv[g].set(key,lev); kn.add(key); return true; }\n"
"/* #720: TASK_ASKNEAR - what somebody living is one instruction from: two values one circuit holds at the same moment, put together. A new ask used to be two known things drawn at random, and the more a region knew the seldomer anybody ever held both: births that\n"
"   improve on the parent ran dry. Leaves the function in aTmp and returns its level, or -1. */\n"
"const askNl=[0,0,0,0]; function askNear(L,g){ const i=L[(aR()*L.length)|0], p=aProg[i]; if(p===null||p.length<1)return -1; const e=(aR()*p.length)|0, r=aReg, l=askNl, lv=askLv[g]; r.fill(0); l[0]=l[1]=l[2]=l[3]=0;\n"
"  for(let q=0;q<=e;q++){ const x=p[q], op=x&15, D=(x>>4)&3, d=D*8, S=(x>>8)&3, s=S*8; if(op===1){ const T=(x>>12)&3, t=T*8; for(let k=0;k<8;k++)r[d+k]=~(r[s+k]&r[t+k]); const v=lv.get(aKey(r,d)); l[D]=v!==undefined?v:Math.max(l[S],l[T]); } else if(op===0){ const f=((x>>8)&7)*8; for(let k=0;k<8;k++)r[d+k]=aIn[f+k]; l[D]=0; } else if(op===2){ for(let k=0;k<8;k++)r[d+k]=r[s+k]; l[D]=l[S]; } }\n"
"  const u=(aR()*4)|0, w=(aR()*4)|0; if(u===w)return -1; for(let k=0;k<8;k++)aTmp[k]=~(r[u*8+k]&r[w*8+k]); return 1+Math.max(l[u],l[w]); }")
r("for(let t=0;t<400&&open<ASK_M/2;t++){ let a=","const near=[]; if(ASK_NEAR)for(let i=0;i<N;i++) if(palive[i]&&aRg[i]===g)near.push(i);\n    for(let t=0;t<400&&open<ASK_M/2;t++){ if(ASK_NEAR){ if(near.length===0)break; const v=askNear(near,g); if(v>=0&&askAdd(0,v,g)){ open++; made=true; } continue; } let a=")
r("askPW[g].length=0; askPL[g].length=0; at.clear(); kn.clear();","askPW[g].length=0; askPL[g].length=0; at.clear(); kn.clear(); askLv[g].clear();")
r("askPW[g].push(x); askPL[g].push(pl[q]|0); kn.add(aKey(x,0)); }","askPW[g].push(x); askPL[g].push(pl[q]|0); { const y=aKey(x,0); kn.add(y); askLv[g].set(y,pl[q]|0); } }")
r("at.set(y,k); kn.add(y); }","at.set(y,k); kn.add(y); askLv[g].set(y,askL[K]); }")
# new material near the end, keener choice of parent, longer cap
r("ASK_CAP=2000,","ASK_CAP=4000,")
r("__tk('__TASK_ASKSEX',7)","__tk('__TASK_ASKSEX',20)")
r("function askMut(p){","const ASK_TAIL=Math.max(0,__tk('__TASK_ASKTAIL',60)|0); function askSpot(n){ return ASK_TAIL>0&&n>ASK_TAIL?n-((aR()*(ASK_TAIL+1))|0):(aR()*(n+1))|0; }   /* #720: TASK_ASKTAIL - new instructions go in among a circuit's last 60, where they stand on everything before them and break nothing; 0: anywhere */\nfunction askMut(p){")
i=s.index("function askMut(p){"); j=s.index("function askBirth("); m=s[i:j]; n=m.count("(aR()*(a.length+1))|0"); assert n==2,(n,m)
s=s[:i]+m.replace("(aR()*(a.length+1))|0","askSpot(a.length)")+s[j:]
open(sys.argv[2],'w').write(s)
