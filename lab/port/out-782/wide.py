# #782: python3 wide.py [out.html] [in.html] - circuits with up to 64 words in hand (TASK_ASKREG=64) and a noise line that counts turned-over inputs (TASK_ASKFLIP=20: at most 20% of turnings change the answer; 0 the line on the grade). At 16 words and FLIP 0 the same world and the same save, bit for bit.
import sys,os
R=os.path.dirname(os.path.abspath(__file__))+'/../../../'; out=sys.argv[1] if len(sys.argv)>1 else 'x.html'; s=open(sys.argv[2] if len(sys.argv)>2 else R+'engine.html').read()
def r(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:110]); s=s.replace(a,b)
i=s.index("const aProg=ASK_ON?new Array(CAP).fill(null):null,"); 
s=s[:i]+"""/* #782: TASK_ASKREG=n - words in hand, 4 to 256 (a power of two). An instruction is op | d<<4 | s<<ASK_SA | t<<ASK_SB: 16 bits up to 16 words, 22 up to 64, 28 past that; a save made with fewer is read into the wider form */
const ASK_RN=Math.max(4,Math.min(256,__tk('__TASK_ASKREG',16)|0)), ASK_WD=ASK_RN>16, ASK_RW=ASK_WD?ASK_RN:16, ASK_FB=ASK_WD?(ASK_RN>64?8:6):4, ASK_IM=(1<<ASK_FB)-1, ASK_SA=4+ASK_FB, ASK_SB=4+2*ASK_FB, ASK_SH=[0,4,ASK_SA,ASK_SB], AskI=ASK_WD?Uint32Array:Uint16Array, askHxOf=n=>n>64?7:n>16?6:4, ASK_HX=askHxOf(ASK_RN); let askRd=4;   /* askRd: hex digits an instruction in the save being read */
function askCv(x){ if(askRd===ASK_HX)return x; const b=askRd===7?8:askRd===6?6:4, m=(1<<b)-1; return (x&15)|((x>>4)&m)<<4|((x>>(4+b))&m)<<ASK_SA|((x>>(4+2*b))&m)<<ASK_SB; }
"""+s[i:]
r("new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0)))","new Uint32Array(8*ASK_RN)")
r("const ASK_REG=Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0)), ARM","const ASK_REG=ASK_RN, ARM")
r("askMk(Uint16Array.from([0|0<<4|0<<8, 0|1<<4|1<<8, 1|2<<4|0<<8|1<<12, 3|2<<4]))","askMk(AskI.from([0|0<<4|0<<ASK_SA, 0|1<<4|1<<ASK_SA, 1|2<<4|0<<ASK_SA|1<<ASK_SB, 3|2<<4]))")
r("const a=new Uint16Array(p.length); let f=0; for(const z of p.b)","const a=new AskI(p.length); let f=0; for(const z of p.b)")
r("askLv=new Array(16).fill(null)","askLv=new Array(ASK_RN).fill(null)"); r("askLh=new Int32Array(16), askLg=new Int32Array(16), askLs=new Uint8Array(16)","askLh=new Int32Array(ASK_RN), askLg=new Int32Array(ASK_RN), askLs=new Uint8Array(ASK_RN)")
# running
r("askNand(D*W,((x>>8)&ARM)*W,((x>>12)&ARM)*W,W)","askNand(D*W,((x>>ASK_SA)&ARM)*W,((x>>ASK_SB)&ARM)*W,W)",2)
r("askMv(D*W,R+((x>>8)&15)%I*W,W)","askMv(D*W,R+((x>>ASK_SA)&ASK_IM)%I*W,W)"); r("askMv(D*W,ASK_REG*W+((x>>8)&15)%askNI*W,W)","askMv(D*W,ASK_REG*W+((x>>ASK_SA)&ASK_IM)%askNI*W,W)")
r("askTake(D,(x>>8)&ARM,W)","askTake(D,(x>>ASK_SA)&ARM,W)",2)
r("b[q]=(b[q]&~0xF00)|(((b[q]>>8)&15)%o)<<8;","b[q]=(b[q]&~(ASK_IM<<ASK_SA))|(((b[q]>>ASK_SA)&ASK_IM)%o)<<ASK_SA;")
# changing
r("(((aR()*16)|0)<<4)|(((aR()*16)|0)<<8)|(((aR()*16)|0)<<12)","(((aR()*ASK_RW)|0)<<4)|(((aR()*ASK_RW)|0)<<ASK_SA)|(((aR()*ASK_RW)|0)<<ASK_SB)")
r("f=(aR()*4)|0, sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0);","f=(aR()*4)|0, sh=ASK_SH[f], v=f===0?((aR()*5)|0):((aR()*ASK_RW)|0);")
r("[(w&~(15<<sh))|(v<<sh)]","[(w&~((f===0?15:ASK_IM)<<sh))|(v<<sh)]")
r("[((x>>4)&0xF0)|(((aR()*askNI)|0)<<8),","[(((x>>ASK_SA)&ASK_IM)<<4)|(((aR()*askNI)|0)<<ASK_SA),")
i=s.index("function askEd(y,del,x,e){"); j=s.index("\n",i); t=s[i:j]; assert t.count("Uint16Array")==2; s=s[:i]+t.replace("Uint16Array","AskI")+s[j:]
i=s.index("function askMerge(p,s){"); j=s.index("function askSameO(",i); t=s[i:j]; assert t.count("Uint16Array")==2; t=t.replace("Uint16Array","AskI")
a="if(C){ askC.a.set(a); askC.b.set(b);"; assert t.count(a)==1; t=t.replace(a,"if(C){ if(ASK_WD){ const m=new Map(), id=x=>{ let y=m.get(x); if(y===undefined)m.set(x,y=m.size); return y; }; for(let q=0;q<a.length;q++)askC.a[q]=id(a[q]); for(let q=0;q<b.length;q++)askC.b[q]=id(b[q]); } else { askC.a.set(a); askC.b.set(b); }"); s=s[:i]+t+s[j:]
# saving and reading
r("function askOh(v){ if(askOp+4>askO.length)askOm(4); const o=askO; for(let k=12;k>=0;k-=4)","function askOh(v){ if(askOp+ASK_HX>askO.length)askOm(ASK_HX); const o=askO; for(let k=ASK_HX*4-4;k>=0;k-=4)")
r("function askUnhex(s){ const a=new Uint16Array(s.length>>2); for(let q=0;q<a.length;q++)a[q]=parseInt(s.slice(q*4,q*4+4),16); return a; }","function askUnhex(s){ const H=askRd, a=new AskI((s.length/H)|0); for(let q=0;q<a.length;q++)a[q]=askCv(parseInt(s.slice(q*H,q*H+H),16)); return a; }")
r("Math.ceil((k.length-1)/4)","Math.ceil((k.length-1)/askRd)"); r("const a=new Uint16Array(l); for(const k of K)","const H=askRd, a=new AskI(l); for(const k of K)"); r("for(let q=0;q<x.length;q+=4)a[w++]=parseInt(x.slice(q,q+4),16);","for(let q=0;q<x.length;q+=H)a[w++]=askCv(parseInt(x.slice(q,q+H),16));")
r("(A.rn||4)-1>=ARM&&A.t.length>0","(A.rn||4)-1>=Math.min(15,ARM)&&A.t.length>0")
r("function askFold(A){ ","function askFold(A){ askRd=askHxOf(A.rn||4); "); r("p.raw===null))return; try{ let r=null;","p.raw===null))return; askRd=askHxOf(A.rn||4); try{ let r=null;"); r("function askOpen1(A){ ","function askOpen1(A){ askRd=askHxOf(A.rn||4); "); r("askU(t,Uint16Array)","AskI.from(askU(t,Uint16Array),askCv)")
r("{ const m=(A.rn||4)-1; if(m<ARM){","{ const m=(A.rn||4)-1; if(m<Math.min(15,ARM)){"); r("d=x&(m<<4), a=x&(m<<8), b=x&(m<<12); u[q]=o===1?o|d|a|b:o===0?(x&0xF0F)|d","d=x&(m<<4), a=x&(m<<ASK_SA), b=x&(m<<ASK_SB); u[q]=o===1?o|d|a|b:o===0?(x&(15|ASK_IM<<ASK_SA))|d")
r("a0=new Uint16Array(65536), a1=new Uint16Array(65536)","a0=new AskI(65536), a1=new AskI(65536)"); r("a0=new Uint16Array(n*2); a1=new Uint16Array(n*2);","a0=new AskI(n*2); a1=new AskI(n*2);"); r("h.length<p.length*4","h.length<p.length*ASK_HX")
# the words a circuit starts from (#780), sixteen in an older save: the rest are empty, and the number of the state is made again
r("S=A.st.s.map(x=>askSt(x.slice(1).map(q=>W[q]),x[0]));","S=A.st.s.map(x=>{ const e=x.slice(1).map(q=>W[q]); if(e.length===ASK_REG)return askSt(e,x[0]); while(e.length<ASK_REG)e.push(askR0[0]); let h=2166136261, g=0x9E3779B9|0; for(const n of e)for(const v of [n.h,n.g]){ h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } return askSt(e,(h>>>0)*2097152+((g>>>0)>>>11)); });")
# drawing
r("leaf:((x>>8)&15)%askNI}:{j,q,r,a:(x>>8)&ARM,b:(x>>12)&ARM}","leaf:((x>>ASK_SA)&ASK_IM)%askNI}:{j,q,r,a:(x>>ASK_SA)&ARM,b:(x>>ASK_SB)&ARM}"); r("if(op===2){ r=(x>>8)&ARM; continue; }","if(op===2){ r=(x>>ASK_SA)&ARM; continue; }")
r("up((x>>8)&ARM,h+1); up((x>>12)&ARM,h+1); } else if(op===2)up((x>>8)&ARM,h);","up((x>>ASK_SA)&ARM,h+1); up((x>>ASK_SB)&ARM,h+1); } else if(op===2)up((x>>ASK_SA)&ARM,h);")
r("-1-((x>>8)&15)%askNI;","-1-((x>>ASK_SA)&ASK_IM)%askNI;"); r("if(op===2){ const r=(x>>8)&ARM;","if(op===2){ const r=(x>>ASK_SA)&ARM;"); r("wait[(x>>8)&ARM].push([A,y]); wait[(x>>12)&ARM].push([C,y]);","wait[(x>>ASK_SA)&ARM].push([A,y]); wait[(x>>ASK_SB)&ARM].push([C,y]);")
r("s=(x>>8)&ARM, t=(x>>12)&ARM, c=(q/S)|0;","s=(x>>ASK_SA)&ARM, t=(x>>ASK_SB)&ARM, c=(q/S)|0;")
# a register's key is known from where it was written down (askPutR) until it is written again; asking for 64 of them a circuit was most of what 64 words cost
r("function askPool(d,W){ const y=aKey(aReg,d,W); let c","function askPool(d,W){ const D=(d/W)|0; if(askLs[D]===0)askSee(D); const y=(askLh[D]>>>0)*2097152+askLg[D]; let c")
# the noise line
r("function askHard(y){","""/* TASK_ASKFLIP=f - WHAT IS NOISE: an ask is refused when turning over one of the inputs it needs changes the answer more than f times in a hundred, over all situations and all those inputs (a coin flip: 50; one of four inputs or fewer is never refused). It has nothing to say of the size of a table: a deep function's table looks
   like noise long before the function is, and under a quarter of a coin flip's grade nothing of more than about a hundred steps was let in (out-782). 0: that line, TASK_ASKNOISE */
const ASK_FLIP=__tk('__TASK_ASKFLIP',0)/100, askPc1=v=>{ v-=(v>>>1)&0x55555555; v=(v&0x33333333)+((v>>>2)&0x33333333); return Math.imul((v+(v>>>4))&0x0F0F0F0F,0x01010101)>>>24; }, askM5=[0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF];
function askFlips(w){ const n=askLeast(w,0,askOW), V=5+(31-Math.clz32(n)); let t=0, m=0; for(let v=0;v<V;v++){ let c=0; if(v<5){ const K=askM5[v], h=1<<v; for(let x=0;x<n;x++)c+=askPc1(((w[x]>>>h)^w[x])&K); } else { const h=1<<(v-5); for(let y=0;y<n;y+=2*h)for(let x=y;x<y+h;x++)c+=askPc1(w[x]^w[x+h]); } if(c>0){ m++; t+=c/(n*16); } } askM=m; return m>0?t/m:0; }
function askHard(y){""")
r("let z=askGrade(aTmp); if(z<1||(askM>4&&ASK_NZ*z>=askZN[askM]))z=-1;","let z; if(ASK_FLIP>0){ z=askFlips(aTmp)>ASK_FLIP&&askM>4?-1:askGrade(aTmp); if(z<1)z=-1; } else { z=askGrade(aTmp); if(z<1||(askM>4&&ASK_NZ*z>=askZN[askM]))z=-1; }")
r("m>12?Math.floor(1.25*askZN[m]/ASK_NZ):0x7FFFFFFF","m>12&&ASK_FLIP<=0?Math.floor(1.25*askZN[m]/ASK_NZ):0x7FFFFFFF"); r("askLim=m>12?1.25*askZN[m]/ASK_NZ:Infinity;","askLim=m>12&&ASK_FLIP<=0?1.25*askZN[m]/ASK_NZ:Infinity;")
r("const askPq=new Uint16Array(ASK_ON?ASK_POOL*ASK_TAIL*ASK_REG:0)","const askPq=new (ASK_RN>64?Uint32Array:Uint16Array)(ASK_ON?ASK_POOL*ASK_TAIL*ASK_REG:0)"); r("Q=new Uint16Array(ASK_REG);","Q=new (ASK_RN>64?Uint32Array:Uint16Array)(ASK_REG);")
# grading in C (gl2.c): a leaf half as dear again, the same answers; and with more than 16 words, where nine candidates in ten are refused as noise, a candidate is refused once the first eighth of its table has cost 1.6 times its share of the line
import re,base64
b=base64.b64encode(open(os.path.dirname(os.path.abspath(__file__))+'/gl2.wasm','rb').read()).decode(); s,k=re.subn(r"atob\('AGFzbQEAAAABEANgAX8AYAJ[A-Za-z0-9+/=]*'\)",lambda m:"atob('"+b+"')",s); assert k==1
r("z=askC.x.grade(OW,m>12&&ASK_FLIP<=0?Math.floor(1.25*askZN[m]/ASK_NZ):0x7FFFFFFF);","L=m>12&&ASK_FLIP<=0?Math.floor(1.25*askZN[m]/ASK_NZ):0x7FFFFFFF, z=askC.x.grade(OW,L,ASK_WD&&L<0x7FFFFFFF?L*0.2|0:0x7FFFFFFF);")
open(out,'w').write(s)
