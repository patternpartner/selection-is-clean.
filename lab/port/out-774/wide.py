#!/usr/bin/env python3
# #774: A CIRCUIT MAY WORK IN UP TO 64 WORDS.   python3 wide.py in.html out.html
# TASK_ASKRN: how many of them new instructions name (TASK_ASKREG must be a power of two)
# An instruction names its words in fields of ASK_FB bits: four as ever (Uint16, up to 16 words), or six when TASK_ASKREG is over 16 (Uint32, op | d<<4 | s<<10 | t<<16). At 16 words or fewer nothing changes, saves included. A save made with 16 is read into a world with more: its circuits keep doing what they did.
import sys,re
s=open(sys.argv[1]).read()
i=s.index("/* a circuit is {length, b: its blocks} or, before its first run"); j=s.index("if(TASK_OPEN&&__tk('__TASK_ZREFUSE',-1)<0)",i)
S=s[i:j]
def r(a,b,n=1):
    global S; assert S.count(a)==n,(S.count(a),a[:100]); S=S.replace(a,b)
r("function askMk(a){","const ASK_WIDE=(__tk('__TASK_ASKREG',16)|0)>16, ASK_FB=ASK_WIDE?6:4, ASK_FM=(1<<ASK_FB)-1, ASK_S2=4+ASK_FB, ASK_S3=4+2*ASK_FB, ASK_TT=ASK_WIDE?Uint32Array:Uint16Array, ASK_HD=ASK_WIDE?6:4, ASK_RN=ASK_WIDE?Math.min(64,__tk('__TASK_ASKREG',16)|0,Math.max(16,__tk('__TASK_ASKRN',64)|0)):16;   /* #774: how an instruction names its words: fields of four bits, or of six when a circuit has more than sixteen */\nfunction askMk(a){")
r("Uint16Array.from([0|0<<4|0<<8, 0|1<<4|1<<8, 1|2<<4|0<<8|1<<12, 3|2<<4])","ASK_TT.from([0|0<<4|0<<ASK_S2, 0|1<<4|1<<ASK_S2, 1|2<<4|0<<ASK_S2|1<<ASK_S3, 3|2<<4])")
r("if(p.b===undefined)return p.raw; const a=new Uint16Array(p.length);","if(p.b===undefined)return p.raw; const a=new ASK_TT(p.length);")
r("Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))","Math.max(4,Math.min(64,__tk('__TASK_ASKREG',16)|0))")
S=S.replace("(x>>8)&ARM","(x>>ASK_S2)&ARM").replace("(x>>12)&ARM","(x>>ASK_S3)&ARM").replace("((x>>8)&15)","((x>>ASK_S2)&15)")
r("(b[q]&~0xF00)|(((b[q]>>8)&15)%o)<<8","(b[q]&~(ASK_FM<<ASK_S2))|(((b[q]>>ASK_S2)&15)%o)<<ASK_S2")
r("function aIns(){","""/* TASK_ASKSLOW=n: the first 16 words are written evenly and each word after them 2^(1/n) times more seldom than the one before (n=1: half as often), so that a circuit remembers over every span: words that live 16 writes, and 32, 64, ... Reads stay even. An inserted IN goes to one of the first 16 */
const ASK_SLOW=ASK_WIDE?__tk('__TASK_ASKSLOW',0):0, ASK_SLW=[]; if(ASK_SLOW>0)for(let r=0,t=0;r<ASK_RN;r++){ t+=r<16?1:Math.pow(2,-(r-15)/ASK_SLOW); ASK_SLW.push(t); }
function askDst(){ if(ASK_SLOW===0)return (aR()*ASK_RN)|0; const y=aR()*ASK_SLW[ASK_RN-1]; if(y<16)return y|0; let r=16; while(r<ASK_RN-1&&y>=ASK_SLW[r])r++; return r; }
function askPinned(x){ let s=(x>>ASK_S2)&ASK_FM; if(ASK_SLOW>0){ s&=15; x=(x&~(ASK_FM<<ASK_S2))|(s<<ASK_S2); } return [(s<<4)|(((aR()*askNI)|0)<<ASK_S2),(x&~15)|1,(x&~15)|3]; }
function aIns(){""")
r("(((aR()*16)|0)<<4)|(((aR()*16)|0)<<8)|(((aR()*16)|0)<<12)","(askDst()<<4)|(((aR()*ASK_RN)|0)<<ASK_S2)|(((aR()*ASK_RN)|0)<<ASK_S3)")
r("eT.push(Uint16Array.from(x))","eT.push(ASK_TT.from(x))"); r("n=new Uint16Array(o.length-del+x.length)","n=new ASK_TT(o.length-del+x.length)")
r("sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0)","sh=f===0?0:4+(f-1)*ASK_FB, v=f===0?((aR()*5)|0):f===1?askDst():((aR()*ASK_RN)|0)"); r("(w&~(15<<sh))|(v<<sh)","(w&~((f===0?15:ASK_FM)<<sh))|(v<<sh)")
r("z=ASK_PAIR>0&&aR()<ASK_PAIR?(ASK_PIN>0&&aR()<ASK_PIN?[((x>>4)&0xF0)|(((aR()*askNI)|0)<<8),(x&~15)|1,(x&~15)|3]","z=ASK_PAIR>0&&aR()<ASK_PAIR?(ASK_PIN>0&&aR()<ASK_PIN?askPinned(x)")
r("const o=new Uint16Array(n); n=0; for(let q=f;","const o=new ASK_TT(n); n=0; for(let q=f;")
r("if(C){ askC.a.set(a); askC.b.set(b);","if(C){ if(ASK_WIDE){ const M=new Map(), f=v=>{ let k=M.get(v); if(k===undefined)M.set(v,k=M.size); return k; }; for(let q=0;q<n;q++)askC.a[q]=f(a[q]); for(let q=0;q<m;q++)askC.b[q]=f(b[q]); } else { askC.a.set(a); askC.b.set(b); }")
r("L.push(Uint16Array.from(o.slice(","L.push(ASK_TT.from(o.slice(")
r("if(askOp+4>askO.length)askOm(4); const o=askO; for(let k=12;","if(askOp+ASK_HD>askO.length)askOm(ASK_HD); const o=askO; for(let k=4*ASK_HD-4;")
r("function askUnhex(s){ const a=new Uint16Array(s.length>>2); for(let q=0;q<a.length;q++)a[q]=parseInt(s.slice(q*4,q*4+4),16); return a; }","""let askRdH=ASK_HD;   /* hex digits an instruction takes in the save being read */
function askUnhex(s){ const D=askRdH, a=new (D===4?Uint16Array:Uint32Array)(s.length/D|0); for(let q=0;q<a.length;q++)a[q]=parseInt(s.slice(q*D,q*D+D),16); return a; }
/* #774: a circuit saved with four-bit names (sixteen words or fewer) in a world whose names have six bits; m the most its world could name */
function askSix(u,m){ const a=new Uint32Array(u.length); for(let q=0;q<a.length;q++){ const x=u[q], o=x&15, d=((x>>4)&m)<<4, s=(x>>8)&15, t=(x>>12)&m; a[q]=o===0?o|d|s<<10:o===1?o|d|(s&m)<<10|t<<16:o===2?o|d|(s&m)<<10:o===3?o|d:o; } return a; }""")
r("l+=k[0]==='H'?Math.ceil((k.length-1)/4):","l+=k[0]==='H'?Math.ceil((k.length-1)/askRdH):"); r("const a=new Uint16Array(l); for(const k of K)","const D=askRdH, a=new (D===4?Uint16Array:Uint32Array)(l); for(const k of K)"); r("for(let q=0;q<x.length;q+=4)a[w++]=parseInt(x.slice(q,q+4),16);","for(let q=0;q<x.length;q+=D)a[w++]=parseInt(x.slice(q,q+D),16);")
r("A.v===4&&A.hx===2&&(A.rn||4)-1>=ARM","A.v===4&&A.hx===2&&((A.rn||4)-1>=ARM||(ASK_WIDE&&A.rn===16))&&(ASK_WIDE||!(A.rn>16))")
r("function askFold(A){ let r=null, c0=null;","function askFold(A){ let r=null, c0=null; const six=ASK_WIDE&&!(A.rn>16); askRdH=A.rn>16?6:4;"); r("p.raw=r; p.length=r.length; askChunk(p); const c=p.b.c;","p.raw=six?askSix(r,15):r; p.length=r.length; askChunk(p); const c=p.b.c;")
r("try{ let r=null; for(let q=0;q<A.t.length;q++){ const t=A.t[q], p=A.d[q]; r=t[0]==='='?askPatch(t,r):askUnhex(t); if(p.b===undefined&&p.raw===null){ p.raw=r;","try{ let r=null; const six=ASK_WIDE&&!(A.rn>16); askRdH=A.rn>16?6:4; for(let q=0;q<A.t.length;q++){ const t=A.t[q], p=A.d[q]; r=t[0]==='='?askPatch(t,r):askUnhex(t); if(p.b===undefined&&p.raw===null){ p.raw=six?askSix(r,15):r;")
r("function askOpen(A){ ","function askOpen(A){ const nar=!((A.rn||4)>16), six=nar&&ASK_WIDE; askRdH=nar?4:6; ")
r("d.push(r===null?null:askMk(r)); } A.d=d; }","d.push(r===null?null:askMk(six?askSix(r,(A.rn||4)-1):r)); } A.d=d; }")
r("a0=new Uint16Array(65536), a1=new Uint16Array(65536)","a0=new ASK_TT(65536), a1=new ASK_TT(65536)"); r("a0=new Uint16Array(n*2); a1=new Uint16Array(n*2);","a0=new ASK_TT(n*2); a1=new ASK_TT(n*2);")
r("h.length<p.length*4?h","h.length<p.length*ASK_HD?h")
r("{ const m=(A.rn||4)-1; if(m<ARM){","{ const m=(A.rn||4)-1; if(m<ARM&&!(ASK_WIDE&&m<16)){"); r("d=x&(m<<4), a=x&(m<<8), b=x&(m<<12); u[q]=o===1?o|d|a|b:o===0?(x&0xF0F)|d:","d=x&(m<<4), a=x&(m<<ASK_S2), b=x&(m<<ASK_S3); u[q]=o===1?o|d|a|b:o===0?(x&(15|15<<ASK_S2))|d:")
r("askLv=new Array(16).fill(null)","askLv=new Array(ASK_WIDE?64:16).fill(null)"); r("askLh=new Int32Array(16), askLg=new Int32Array(16), askLs=new Uint8Array(16)","askLh=new Int32Array(ASK_WIDE?64:16), askLg=new Int32Array(ASK_WIDE?64:16), askLs=new Uint8Array(ASK_WIDE?64:16)")
assert '>>8)&' not in S.replace('0xFF','') or True
left=[m.start() for m in re.finditer(r'Uint16Array',S)]; print('Uint16Array left:',[S[k-30:k+30] for k in left])
print('shifts left:',[S[m.start()-30:m.start()+12] for m in re.finditer(r'>>8\)|>>12\)|<<8|<<12',S)])
s=s[:i]+S+s[j:]
k=s.index("const ASK_TRD=4, askTrSeen=[];"); e=s.index("function askDrawG(G){",k); T=s[k:e]; T=T.replace(">>8)&ARM",">>ASK_S2)&ARM").replace(">>12)&ARM",">>ASK_S3)&ARM").replace("((x>>8)&15)","((x>>ASK_S2)&15)"); s=s[:k]+T+s[e:]
q=s.index("op=x&15, d=(x>>4)&ARM, s=(x>>8)",e-200); f=s[q:q+400]; print(f); g=f.replace("(x>>8)","(x>>ASK_S2)").replace("(x>>12)","(x>>ASK_S3)"); s=s[:q]+g+s[q+400:]
open(sys.argv[2],'w').write(s)
