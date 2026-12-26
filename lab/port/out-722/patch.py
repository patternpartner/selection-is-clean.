# #722: asks where new parts can go, the hardest of four; a new part computes and shows. python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("__tk('__TASK_ASKMU',.8)","__tk('__TASK_ASKMU',.08)"); r("__tk('__TASK_ASKDEL',100)","__tk('__TASK_ASKDEL',20)"); r("__tk('__TASK_ASKSEX',20)","__tk('__TASK_ASKSEX',60)"); r("__tk('__TASK_ASKTAIL',60)","__tk('__TASK_ASKTAIL',20)")
r("q<ASK_SEX&&t<64;t++","q<ASK_SEX&&t<ASK_TRY;t++")
r("function askSpot(n)","const ASK_NTIP=(__tk('__TASK_ASKNTIP',1)|0)!==0, ASK_NEARK=Math.max(1,__tk('__TASK_ASKNEARK',4)|0), ASK_PAIR=__tk('__TASK_ASKPAIR',500)/1000, ASK_TRY=ASK_SEX>20?64+4*ASK_SEX:64;\n"
"/* #722: TASK_ASKNTIP=1 - the two held values an ask is made of are taken among the last TASK_ASKTAIL places, where new instructions go: asked for anywhere else, the one step could not be taken. TASK_ASKNEARK=k - of k such asks the hardest is put on the list, one at or over half a coin flip's grade for the inputs it needs passed over.\n"
"   TASK_ASKPAIR - that share (in thousandths) of new instructions is a NAND together with the OUT that shows it: a skill was two lucky births, now it can be one */\n"
"const askZN=[0,0,0,0,999,26,56,114,234], askGw=new Uint32Array(8); function askSz(off,m,neg){ if(m===5){ let x=askGw[off]; if(neg)x=~x; x>>>=0; return x===0?-1:x===0xFFFFFFFF?-2:taskSz5(x|0); } const h=1<<(m-6); let eq=true; for(let x=0;x<h;x++) if(askGw[off+x]!==askGw[off+h+x]){ eq=false; break; } if(eq)return askSz(off,m-1,neg);\n"
"  const a=askSz(off,m-1,neg), b=askSz(off+h,m-1,neg); if(a<0&&b<0)return a===-1?0:1; if(a===-1)return b+4; if(b===-1)return a+5; if(a===-2)return 1+askSz(off+h,m-1,!neg); if(b===-2)return 2+askSz(off,m-1,!neg); return a+b+4; }\n"
"function askHard(){ askGw.set(aTmp); const z=Math.min(askSz(0,8,false),askSz(0,8,true)); if(z<1)return -1; let m=0; for(let v=0;v<8;v++){ let d=false; if(v<5){ const K=[0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF][v], h=1<<v; for(let x=0;x<8&&!d;x++)d=(((askGw[x]>>>h)^askGw[x])&K)!==0; } else { const h=1<<(v-5); for(let x=0;x<8&&!d;x++) if(!(x&h))d=askGw[x]!==askGw[x|h]; } if(d)m++; } return m>4&&2*z>=askZN[m]?-1:z; }\n"
"const askBw=new Uint32Array(8); function askNearK(L,g){ if(ASK_NEARK<2)return askNear(L,g); let bz=-1, bl=-1; for(let k=0;k<ASK_NEARK;k++){ const v=askNear(L,g); if(v<0||askLv[g].has(aKey(aTmp,0)))continue; const z=askHard(); if(z>bz){ bz=z; bl=v; askBw.set(aTmp); } } if(bz<0)return -1; aTmp.set(askBw); return bl; }\n"
"function askSpot(n)")
r("const e=(aR()*p.length)|0, r=aReg, l=askNl","const e=ASK_NTIP&&ASK_TAIL>0&&p.length>ASK_TAIL?p.length-1-((aR()*ASK_TAIL)|0):(aR()*p.length)|0, r=aReg, l=askNl")
r("const v=askNear(near,g); if(v>=0&&askAdd","const v=askNearK(near,g); if(v>=0&&askAdd")
r("a.splice(askSpot(a.length),0,aIns()); }","const y=askSpot(a.length), x=aIns(); if(ASK_PAIR>0&&aR()<ASK_PAIR)a.splice(y,0,(x&~15)|1,(x&~15)|3); else a.splice(y,0,x); }")
r("ASK_CAP=4000,","ASK_CAP=8000,")   # longest circuit: the model would reach 4,000 within a night
open(sys.argv[2],'w').write(s)
