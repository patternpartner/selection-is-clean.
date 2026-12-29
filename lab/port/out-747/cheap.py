#!/usr/bin/env python3
# #748: the same circuits for less time and memory (for #747's build).  python3 cheap.py in.html out.html
#  1. A register is written down once, however many circuits hold it: a state of the registers is sixteen names (askReg: a table at its least length and its key), interned by key. Loading a state copies only the registers that differ from what the live ones hold.
#  2. A register's key is worked out once after it is written: an OUT and the block's end shared the sum, twice. A state's number is made of the sixteen keys.
#  3. A grade is a pure function of the function: the last 65,536 graded are remembered by key.  4. The grade itself, and the side-by-side table of a merge, are in C (gl.c, made by gl.sh into the file named third); an edit is looked for from the end of a circuit, where nearly all of them are.
import sys, base64
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# --- live registers: askLv[d] the name of what register d holds, or null; askLh, askLg its key's halves when askLs[d]
i=s.index("/* the state of the registers as one number, the same however many inputs are open */"); j=s.index("function askWho(w)",i)
s=s[:i]+r'''/* #748: A REGISTER WRITTEN DOWN ONCE. A state of the registers is an array of names, one a register: {h, g: the two halves of its key, w: its table at its least length}; the same table has the same name (askNm, begun again at every askThin from the states that are kept). askLv says which name a live register holds (null: not written down),
   askLh and askLg its key when askLs says it is known. So a state costs what is new in it, loading one copies what differs, and a key is summed once however often it is shown */
const askNo={h:0,g:0,w:null}; let askLv=new Array(16).fill(null), askNm=new Map(); const askLh=new Int32Array(16), askLg=new Int32Array(16), askLs=new Uint8Array(16);
function askForget(){ askLv.fill(null); askLs.fill(0); }   /* the live registers were written by other hands */
function askSee(d){ const W=askOW, o=d*W, r=aReg; let c=W===8?8:askLeast(r,o,W), w=r, y=o; if(c>128){ askSums(r,o,c); w=askL; y=16; c=16; } let h=2166136261, g=0x9E3779B9|0; for(const z=y+c;y<z;y++){ const v=w[y]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } askLh[d]=h; askLg[d]=g>>>11; askLs[d]=1; }
function askNum(){ let h=2166136261, g=0x9E3779B9|0; for(let d=0;d<ASK_REG;d++){ if(askLs[d]===0)askSee(d); let v=askLh[d]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; v=askLg[d]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } return (h>>>0)*2097152+((g>>>0)>>>11); }   /* the state as one number, the same however many inputs are open */
function askSnap(){ const W=askOW, S=new Array(ASK_REG); for(let d=0;d<ASK_REG;d++){ let n=askLv[d]; if(n===null){ if(askLs[d]===0)askSee(d); const k=(askLh[d]>>>0)*2097152+askLg[d]; n=askNm.get(k); if(n===undefined){ const o=d*W; n={h:askLh[d],g:askLg[d],w:aReg.slice(o,o+askLeast(aReg,o,W))}; askNm.set(k,n); } askLv[d]=n; } S[d]=n; } return S; }
function askPutR(S){ const W=askOW; for(let d=0;d<ASK_REG;d++){ const n=S[d]; if(askLv[d]===n)continue; const o=d*W, w=n.w, l=w.length; if(W<=32)for(let x=0;x<W;x++)aReg[o+x]=w[x&(l-1)]; else { aReg.set(w,o); for(let x=l;x<W;x*=2)aReg.copyWithin(o+x,o,o+x); } askLv[d]=n; askLh[d]=n.h; askLg[d]=n.g; askLs[d]=1; } }
'''+s[j:]
# --- a block
i=s.index("let askRx=null, askRr=null; function askBlock("); j=s.index("function askThin()",i)
s=s[:i]+r'''function askBlock(o,e,i,end,go){ const A=askKa, B=askKb, W=askOW, I=askNI, R=ASK_REG*W; if(go!==true)askPutR(e); let n=0; for(let q=0;q<o.length;q++){ const x=o[q], op=x&15, D=(x>>4)&ARM; if(op===1){ askNand(D*W,((x>>8)&ARM)*W,((x>>12)&ARM)*W,W); askLv[D]=null; askLs[D]=0; }
    else if(op===3){ if(askLs[D]===0)askSee(D); A[n]=askLh[D]; B[n++]=askLg[D]; }
    else if(op===0){ askMv(D*W,R+((x>>8)&15)%I*W,W); askLv[D]=null; askLs[D]=0; } else if(op===2)askTake(D,(x>>8)&ARM,W); }
  const j=askNum(); return {o,e,x:end?null:askSnap(),i,j,a:A.slice(0,n),b:B.slice(0,n),v:0,h:null}; }
function askTake(D,s,W){ if(D===s)return; if(askLv[D]===null||askLv[D]!==askLv[s])askMv(D*W,s*W,W); askLv[D]=askLv[s]; askLh[D]=askLh[s]; askLg[D]=askLg[s]; askLs[D]=askLs[s]; }
function askAtB(B,f){ let k=f; for(;;k--){ if(k===0)return askGo(B,0,f,askR0); if(k<B.length&&B[k].e!==null)return askGo(B,k,f,B[k].e); if(B[k-1].x!==null)return askGo(B,k,f,B[k-1].x); } }
function askGo(B,k,f,e){ if(k===f)return e; askPutR(e); for(;k<f;k++)for(const x of B[k].o)askStep(x); return askSnap(); }
'''+s[j:]
r("let askR0=new Uint32Array(8*Math.max(4,Math.min(16,__tk('__TASK_ASKREG',16)|0))), askS0=0,","let askR0=null, askS0=0,")
r("function askAtB(B,f){ let k=f;","askR0=(()=>{ askForget(); aReg.fill(0); return askSnap(); })();\nfunction askAtB(B,f){ let k=f;")
# --- looks: names begin again
r("for(const z of K)if(z.e===undefined)z.e=null; askIn=new Map(); askInN=0; }","for(const z of K)if(z.e===undefined)z.e=null; askIn=new Map(); askInN=0;\n  askNm=new Map(); const nm=S=>{ for(const n of S)askNm.set((n.h>>>0)*2097152+n.g,n); }; nm(askR0); for(const z of K)if(z.e!==null)nm(z.e); }")
# --- one from a save
r("if(!live){ e=askAtB(out,n); aReg.set(e); askRx=null; } if((n&M)!==0)e=null; else if(e===null)e=aReg.slice();","if(!live){ e=askAtB(out,n); askPutR(e); } if((n&M)!==0)e=null; else if(e===null)e=askSnap();")
# --- more inputs: a table at its least length says the same at every width
r("const rep=r=>{ if(W===w||r===null)return r; const a=new Uint32Array(ASK_REG*W); for(let d=0;d<ASK_REG;d++)for(let x=0;x<W;x++)a[d*W+x]=r[d*w+x%w]; return a; }, fix=","const fix=")
r(" R=new Map([[askR0,null]]), rr=r=>{ let a=R.get(r); if(!a&&r!==null)R.set(r,a=rep(r)); return a||null; },","")
r("e:rr(z.e),x:rr(z.x),","e:z.e,x:z.x,"); r("askR0=rr(askR0); /* askS0, its number, does not change */ askMem(W,n); askRx=null;","askMem(W,n); askForget();")
r("const o=askNI, w=askOW, W=Math.max(8,1<<(n-5));","const o=askNI, W=Math.max(8,1<<(n-5));")
# --- the ends of circuits, and one instruction by itself
r("{ const e=askAtB(B,k); askRx=null; r.set(e); }","askPutR(askAtB(B,k));")
r("function askStep(x){ askRx=null; const r=aReg, W=askOW, op=x&15, d=((x>>4)&ARM)*W, s=((x>>8)&ARM)*W; if(op===1)askNand(d,s,((x>>12)&ARM)*W,W); else if(op===0){ askMv(d,ASK_REG*W+((x>>8)&15)%askNI*W,W); } else if(op===2)askMv(d,s,W); }",
  "function askStep(x){ const W=askOW, op=x&15, D=(x>>4)&ARM; if(op===1){ askNand(D*W,((x>>8)&ARM)*W,((x>>12)&ARM)*W,W); askLv[D]=null; askLs[D]=0; } else if(op===0){ askMv(D*W,ASK_REG*W+((x>>8)&15)%askNI*W,W); askLv[D]=null; askLs[D]=0; } else if(op===2)askTake(D,(x>>8)&ARM,W); }")
# --- the drawing
r("const e=askAtB(B,k), outs=[]; askRx=null; aReg.set(e); let q=0;","const e=askAtB(B,k), outs=[]; askPutR(e); let q=0;"); r("aReg.set(keep); askRx=null; if(P.l.length<3)","aReg.set(keep); askForget(); if(P.l.length<3)")
# --- grades remembered
r("function askHard(){ const z=askGrade(aTmp); return z<1||(askM>4&&ASK_NZ*z>=askZN[askM])?-1:z; }","""const askGk=new Float64Array(ASK_ON?65536:0), askGv=new Int32Array(ASK_ON?65536:0), askGm=new Uint8Array(ASK_ON?65536:0);   /* #748: the grades last worked out, by the function's key */
function askHard(y){ const l=y%2097152, q=(l^((y-l)/2097152))&65535; if(askGk[q]===y){ askM=askGm[q]; return askGv[q]; } let z=askGrade(aTmp); if(z<1||(askM>4&&ASK_NZ*z>=askZN[askM]))z=-1; askGk[q]=y; askGv[q]=z; askGm[q]=askM; return z; }""")
r("let h=askHard();","let h=askHard(y);")
# --- C: grades and merges
b=base64.b64encode(open(sys.argv[3],'rb').read()).decode()
r("const ASK_NZ=__tk('__TASK_ASKNOISE',4); let askM=0; function askGrade(w){ const OW=askLeast(w,0,askOW), V=5+(31-Math.clz32(OW));","/* #748: the grade and askMerge's table in C (lab/port/out-747/gl.c, the same answers; TASK_ASKC=0 or no WebAssembly: the words here). It wants the sizes of four-input functions, which taskSz5 says of a word whose halves are the same */\nlet askC=null; if(ASK_ON&&(__tk('__TASK_ASKC',1)|0)!==0)try{ const x=new WebAssembly.Instance(new WebAssembly.Module(Uint8Array.from(atob('"+b+"'),c=>c.charCodeAt(0))),{}).exports, m=x.memory.buffer, t=new Uint8Array(m,x.S4.value,65536); for(let q=0;q<65536;q++)t[q]=taskSz5((q|(q<<16))|0); askC={x,w:new Uint32Array(m,x.W.value,2048),a:new Uint16Array(m,x.A.value,256),b:new Uint16Array(m,x.B.value,256),t:new Uint16Array(m,x.T.value,257*257),s:new Int32Array(m,x.span.value,1)}; }catch(e){ askC=null; }\nconst ASK_NZ=__tk('__TASK_ASKNOISE',4); let askM=0; function askGrade(w){ const OW=askLeast(w,0,askOW), V=5+(31-Math.clz32(OW)); if(askC!==null&&OW<=2048){ if(OW===w.length)askC.w.set(w); else for(let x=0;x<OW;x++)askC.w[x]=w[x]; askC.x.spans(OW); const m=askM=askC.s[0], z=askC.x.grade(OW,m>12?Math.floor(1.25*askZN[m]/ASK_NZ):0x7FFFFFFF); return z===-9?askZN[m]:z; }")
r("const n=a.length, m=b.length, w=m+1, T=askMt; for(let y=0;y<=m;y++)T[n*w+y]=0; for(let q=0;q<n;q++)T[q*w+m]=0; for(let x=n-1;","const n=a.length, m=b.length, w=m+1, C=askC!==null&&ASK_MGL<=256, T=C?askC.t:askMt; if(C){ askC.a.set(a); askC.b.set(b); askC.x.side(n,m); } else { for(let y=0;y<=m;y++)T[n*w+y]=0; for(let q=0;q<n;q++)T[q*w+m]=0; } if(!C)for(let x=n-1;")
# --- edits: y places in, e all of them
r("function askEd(L,y,del,x){ let k=0, f=0; for(;k<L.length-1;k++){ const l=L[k].o!==undefined?L[k].o.length:L[k].length; if(y<f+l)break; f+=l; }","function askEd(L,y,del,x,e){ let k=0, f=0; if(y>e>>1&&L.length>0){ k=L.length-1; f=e-(L[k].o!==undefined?L[k].o.length:L[k].length); while(k>0&&y<f){ k--; f-=L[k].o!==undefined?L[k].o.length:L[k].length; } } else for(;k<L.length-1;k++){ const l=L[k].o!==undefined?L[k].o.length:L[k].length; if(y<f+l)break; f+=l; }")
r("askEd(L,q,1,[(askAt1(B,q)&~(15<<sh))|(v<<sh)]); }","askEd(L,q,1,[(askAt1(B,q)&~(15<<sh))|(v<<sh)],e); }"); r("askEd(L,y,0,z); e+=z.length;","askEd(L,y,0,z,e); e+=z.length;"); r("askEd(L,(aR()*e)|0,1,[]); e--;","askEd(L,(aR()*e)|0,1,[],e); e--;")
r("for(let q=0;q<l;q++)x.push(askAt1(L,f+q)); askEd(L,askSpot(e),0,x);","{ let k=0, y=f, o; for(;k<L.length;k++){ o=L[k].o!==undefined?L[k].o:L[k]; if(y<o.length)break; y-=o.length; } for(let q=0;q<l;q++){ while(y>=o.length){ o=L[++k]; if(o.o!==undefined)o=o.o; y=0; } x.push(o[y++]); } } askEd(L,askSpot(e),0,x,e);")
# --- a look counts who does each OPEN ask, and only every eighth look asks about the others
r("c=new Int32Array(E); askCount(near,c);","c=new Int32Array(E); { let W=null; if(!shw){ W=[]; for(let f=0;f<askHi;f++)for(let k=Bk+f*32, e=k+32;k<e;k++) if(askOn[k]!==0&&askMast[k]===0){ W.push(f); break; } } askCount(near,c,W); }")
r("function askCount(L,c){ const D=12,","function askCount(L,c,F){ if(F){ const n=F.length, D=12, P=new Int32Array(n*D); for(const i of L)for(let q=0, b=i*ASK_FW, j0=0;q<n;q++,j0+=D){ let v=aCan[b+F[q]]|0, j=j0; while(v!==0){ const t=P[j]; P[j]=t^v; v&=t; j++; } } for(let q=0;q<n;q++)for(let d=0;d<D;d++){ let v=P[q*D+d]; while(v!==0){ const t=v&-v; c[F[q]*32+31-Math.clz32(t)]+=1<<d; v^=t; } } return; } const D=12,")
# --- a save compares relatives from where their shared blocks end
r("function askDiff(p,r){ const n=p.length, m=r.length; let i=0, j=0, lit='', sk=0, o='=', bad=0;","function askDiff(p,r,P){ const n=p.length, m=r.length; let i=0, j=0, lit='', sk=0, o='=', bad=0; if(P>0){ while(i<n&&i<m&&p[i]===r[i])i++; j=i; o+='C'+(P+i).toString(36); }")
r("let last=null, lf=null; for(const p of [...m.keys()].sort(askCmp)){ if(last===null||askCmp(p,last)!==0){ const f=askFlat(p), h=last===null?null:askDiff(f,lf); t.push(h!==null&&h.length<p.length*4?h:askHex(f)); last=p; lf=f; }",
  "let last=null; const from=(p,k,P)=>{ const a=new Uint16Array(p.length-P); let f=0; for(;k<p.b.length;k++){ a.set(p.b[k].o,f); f+=p.b[k].o.length; } return a; };   /* #748: from where the blocks they share end; whole circuits laid out one by one were a gigabyte a save */\n  for(const p of [...m.keys()].sort(askCmp)){ if(last===null||askCmp(p,last)!==0){ let h=null; if(last!==null){ const A=p.b, B=last.b; let k=0, P=0; while(k<A.length&&k<B.length&&A[k]===B[k])P+=A[k++].o.length; if(P<6)k=P=0; h=askDiff(from(p,k,P),from(last,k,P),P); } t.push(h!==null&&h.length<p.length*4?h:askHex(askFlat(p))); last=p; }")
assert 'askRx' not in s and 'askRr' not in s and 'askState' not in s, [s.count(x) for x in ('askRx','askRr','askState')]
open(sys.argv[2],'w').write(s)
