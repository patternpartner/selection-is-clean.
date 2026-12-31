#!/usr/bin/env python3
# #781: DOES A MASTERED SKILL COME ROUND AGAIN?   python3 ever.py IN OUT.   Counters only: no draw is taken and nothing reads them back.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askGrow(){","""/* #781: HOW OFTEN IS AN ASK MASTERED THAT WAS MASTERED BEFORE, had left the list, and came again? One key in 256 is remembered for good, so the share is exact on that sample for the life of a universe, reloads and all, for 8 bytes a key. A save has it as ask.ev=[mastered, of them not for the first time, keys]; a save without it starts from what is on the list. Read by nobody in here */
let askEv=new Set(), askEvN=0, askEvB=0; function askEver(y){ if(y%256!==0)return; askEvN++; if(askEv.has(y))askEvB++; else askEv.add(y); }
function askEvLoad(A){ askEv=new Set(); askEvN=askEvB=0; if(A&&Array.isArray(A.ev)){ askEvN=A.ev[0]|0; askEvB=A.ev[1]|0; for(const y of askUnpack(A.ev[2]))askEv.add(y); } else for(let K=0;K<askOn.length;K++) if(askOn[K]&&askMast[K]!==0&&askKy[K]%256===0)askEv.add(askKy[K]); }
function askGrow(){""")
r("askMast[K]=++askN; askOw[K>>5]--; }","askMast[K]=++askN; askOw[K>>5]--; askEver(askKy[K]); }")
r("function askLoad(A){ askLoad0(A); askSettle(A);","function askLoad(A){ askLoad0(A); askEvLoad(A); askSettle(A);")
r("if(ASK_KIN&&(kdN>0||kdRe))o.kh=kdSave(); return o; }","if(ASK_KIN&&(kdN>0||kdRe))o.kh=kdSave(); if(askEv.size>0)o.ev=[askEvN,askEvB,askPack([...askEv])]; return o; }")
r("tEv.aKeep=ASK_KEEP;","tEv.aKeep=ASK_KEEP; tEv.aEver=askEvN; tEv.aBack=askEvB;")
open(sys.argv[2],'w').write(s)
