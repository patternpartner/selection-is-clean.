#!/usr/bin/env python3
# #768: A LIST WITHOUT A LAST PLACE IN REACH.  python3 room.py in.html out.html    8,388,576 asks for 2,097,120, circuits to 16M instructions for 4M; the arrays of a list grow with it (they stood at full size from the start: 40 MB a universe). The same world until the old list would have filled
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("?524256:2097120,Math.max(64,(__tk('__TASK_ASKLIST',2097120)|0)&~31))","?524256:8388576,Math.max(64,(__tk('__TASK_ASKLIST',8388576)|0)&~31))")
r("__tk('__TASK_ASKCAP',4000000)","__tk('__TASK_ASKCAP',16000000)")
i=s.index("class AskIx{"); j=s.index("const askAt=Array.from",i); c=s[i:j]
for a,b in ((">>>21",">>>23"),("<<21","<<23"),("&2097151","&8388607")): assert a in c; c=c.replace(a,b)
s=s[:i]+c+s[j:]
r("else 11 bits of the key and the place in the list, plus one","else 9 bits of the key and the place in the list, plus one (#768: 23 bits for the place, 21 before)")
i=s.index("function askHits(z,g){"); j=s.index("\n",i); c=s[i:j]
for a,b in ((">>>21",">>>23"),("&2097151","&8388607")): assert a in c; c=c.replace(a,b)
s=s[:i]+c+s[j:]
r("askEach=f=>Array.from({length:ASK_RG},f), askKy=new Float64Array(ASK_MM), askGr=new Int16Array(ASK_MM), askSp=new Uint8Array(ASK_MM), askOn=new Uint8Array(ASK_MM), askMast=new Int32Array(ASK_MM), askBorn=new Int32Array(ASK_MM), askKnown=askEach(()=>new Set());",
  "askEach=f=>Array.from({length:ASK_RG},f), ASK_M0=ASK_RG>1?ASK_MM:Math.min(ASK_MM,65536), askKnown=askEach(()=>new Set()); let askKy=new Float64Array(ASK_M0), askGr=new Int16Array(ASK_M0), askSp=new Uint8Array(ASK_M0), askOn=new Uint8Array(ASK_M0), askMast=new Int32Array(ASK_M0), askBorn=new Int32Array(ASK_M0);\n/* #768: a list's arrays grow with it, a quarter at a time (one list only; with regions they stand one after another at full size) */\nfunction askRoom(n){ let l=askOn.length; if(n<=l)return; while(l<n)l+=l>>2; l=Math.min(ASK_MM,(l+31)&~31); const g=a=>{ const b=new a.constructor(l); b.set(a); return b; }; askKy=g(askKy); askGr=g(askGr); askSp=g(askSp); askOn=g(askOn); askMast=g(askMast); askBorn=g(askBorn); dGo=new Uint8Array(l); }\n")
r("function askPut(K,key,gr,sp,mast,born){ if(mast===0)askOw[K>>5]++; askKy[K]=key; askGr[K]=gr; askSp[K]=sp; askOn[K]=1; askMast[K]=mast; askBorn[K]=born; const f=((K%ASK_M)>>5)+1; if(f>askHi)askHi=f; }",
  "function askPut(K,key,gr,sp,mast,born){ const f=((K%ASK_M)>>5)+1; if(f>askHi){ askHi=Math.min(ASK_M>>5,(f+4095)&~4095); if(ASK_RG===1)askRoom(askHi*32); } if(mast===0)askOw[K>>5]++; askKy[K]=key; askGr[K]=gr; askSp[K]=sp; askOn[K]=1; askMast[K]=mast; askBorn[K]=born; }   /* askHi goes up 131,072 asks at a time: to fit, every table of who does what was made again whenever the list grew, which is at every look */")
r("is=U?null:new Uint8Array(ASK_M);","is=U?null:new Uint8Array(askHi*32);")
r("for(let K=0;K<ASK_MM;K++) if(askOn[K]&&askMast[K]>askN","for(let K=0;K<askOn.length;K++) if(askOn[K]&&askMast[K]>askN")
r("let om=64; for(let k=0;k<ASK_MM;k++)","let om=64; for(let k=0;k<askOn.length;k++)")
r("askGoneZ=[], dGo=new Uint8Array(ASK_ON?ASK_M:0); let dA=","askGoneZ=[]; let dGo=new Uint8Array(ASK_ON?(ASK_RG>1?ASK_M:ASK_M0):0), dA=")
open(sys.argv[2],'w').write(s)
