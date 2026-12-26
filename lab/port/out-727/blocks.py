# #727: CIRCUITS IN SHARED BLOCKS, byte-identical. python3 blocks.py in out   (in = x-B)
import sys
s=open(sys.argv[1]).read()
def cut(a,b,new):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
cut("/* #727: a circuit is run once. What it shows","function aIns(){","""/* #727: A CIRCUIT IS A CHAIN OF SHARED BLOCKS (p.b). A block is up to ASK_BL instructions, the registers it was entered with (e) and left (x), and the key of every function it shows (a, b: two halves). A child shares its parent's blocks: only a block a copying error fell in is run again, and those after it only until the
   registers are the parent's once more, which takes a few instructions. When a region's list changes, each block is looked up again once (h: the asks it meets, v: for which table), however many creatures carry it. So a copy costs what changed and not the whole length. Same answers as running it all. */
const ASK_BL=512, ASK_R0=new Uint32Array(32), askKa=new Int32Array(ASK_BL+8), askKb=new Int32Array(ASK_BL+8), askKh=new Uint16Array(ASK_BL+8), askVer=askEach(()=>0); let askVn=0, askIn=new Map(), askInN=0;
function askSame(a,b){ if(a===b)return true; for(let k=0;k<32;k++) if(a[k]!==b[k])return false; return true; }
function askBlock(o,e){ const r=aReg, A=askKa, B=askKb; r.set(e); let n=0; for(let q=0;q<o.length;q++){ const x=o[q], op=x&15, d=(x>>1)&24; if(op===1){ const s=(x>>5)&24, t=(x>>9)&24; r[d]=~(r[s]&r[t]); r[d+1]=~(r[s+1]&r[t+1]); r[d+2]=~(r[s+2]&r[t+2]); r[d+3]=~(r[s+3]&r[t+3]); r[d+4]=~(r[s+4]&r[t+4]); r[d+5]=~(r[s+5]&r[t+5]); r[d+6]=~(r[s+6]&r[t+6]); r[d+7]=~(r[s+7]&r[t+7]); }
    else if(op===3){ let h=2166136261, g=0x9E3779B9|0; for(let y=d;y<d+8;y++){ const v=r[y]; h=Math.imul(h^v,16777619); h^=h>>>13; g=Math.imul(g^v,0x85EBCA6B); g^=g>>>15; } A[n]=h; B[n++]=g>>>11; }
    else if(op===0){ const s=(x>>5)&56; for(let k=0;k<8;k++)r[d+k]=aIn[s+k]; } else if(op===2){ const s=(x>>5)&24; for(let k=0;k<8;k++)r[d+k]=r[s+k]; } }
  return {o,e,x:r.slice(),a:A.slice(0,n),b:B.slice(0,n),v:0,h:null}; }
function askChain(L){ const out=[]; let e=ASK_R0; for(const z of L){ if(z.o!==undefined&&askSame(z.e,e)){ out.push(z); e=z.x; continue; } const o=z.o!==undefined?z.o:z; if(o.length===0)continue; if(o.length<=ASK_BL){ const k=askBlock(o,e); out.push(k); e=k.x; } else { const m=o.length>>1, k=askBlock(o.slice(0,m),e), l=askBlock(o.slice(m),k.x); out.push(k,l); e=l.x; } } return out; }   /* L: blocks, and bare instructions where something changed */
function askChunk(p){ const out=[]; let e=ASK_R0; if(askInN>40000){ askIn=new Map(); askInN=0; } for(let f=0;f<p.length;){ let q=f, h=2166136261; for(;;){ h=Math.imul(h^p[q],16777619); q++; if(q>=p.length||q-f>=ASK_BL||(q-f>=32&&((Math.imul(p[q-1],0x9E3779B1)^Math.imul(p[q-2],0x85EBCA77))>>>9&127)===0))break; } h^=e[0]^e[9]^e[18]^e[27];
    let L=askIn.get(h), k=null; if(L!==undefined)for(const z of L) if(z.o.length===q-f&&askSame(z.e,e)){ let y=0; while(y<q-f&&z.o[y]===p[f+y])y++; if(y===q-f){ k=z; break; } } if(k===null){ k=askBlock(p.slice(f,q),e); if(L===undefined)askIn.set(h,L=[]); L.push(k); askInN++; } out.push(k); e=k.x; f=q; } return p.b=out; }   /* one that comes whole, from a save: cut where its own content says, so that relatives are cut alike and share again */
function askHits(z,g){ const HA=askHa[g], HB=askHb[g], HV=askHv[g], K=(1<<ASK_HB)-1, A=z.a, B=z.b, H=askKh; let n=0; for(let q=0, e=A.length;q<e;q++){ const h=A[q], lo=B[q]; let y=(h^lo)&K, k; while((k=HV[y])!==0&&(HA[y]!==h||HB[y]!==lo))y=(y+1)&K; if(k!==0)H[n++]=k-1; } z.h=H.slice(0,n); z.v=askVer[g]; return z.h; }
function askEval(i){ const g0=aRg[i], lb=g0*ASK_M, p=aProg[i], b=i*ASK_FW; aCan.fill(0,b,b+ASK_FW); aSum[i]=0; aN[i]=0; if(p===null)return; if(askDirty[g0])askTable(g0); const V=askVer[g0]; let sum=0, n=0;
  for(const z of p.b!==undefined?p.b:askChunk(p)){ const H=z.v===V?z.h:askHits(z,g0); for(let q=0, e=H.length;q<e;q++){ const k=H[q], f=b+(k>>5), m=1<<(k&31); if((aCan[f]&m)===0){ aCan[f]|=m; sum+=askPay[lb+k]; n++; } } }
  aSum[i]=sum; aN[i]=n; }
""")
r("A[x]=hi; B[x]=lo; V[x]=k+1; } askDirty[g]=false; }","A[x]=hi; B[x]=lo; V[x]=k+1; } askDirty[g]=false; askVer[g]=++askVn; }")
cut("const askPut=(a,y,x)=>{","let __askB=0, askNb=0; function askBirth","""const ASK_LQ=Math.log(1-ASK_MU);
function askEd(L,y,del,x){ let k=0, f=0; for(;k<L.length-1;k++){ const l=L[k].o!==undefined?L[k].o.length:L[k].length; if(y<f+l)break; f+=l; } if(L.length===0){ L.push(Uint16Array.from(x)); return; } const o=L[k].o!==undefined?L[k].o:L[k], a=y-f, n=new Uint16Array(o.length-del+x.length); n.set(o.subarray(0,a)); n.set(x,a); n.set(o.subarray(a+del),a+x.length); L[k]=n; }   /* at place y take del out and put x in */
function askAt1(L,y){ for(const z of L){ const o=z.o!==undefined?z.o:z; if(y<o.length)return o[y]; y-=o.length; } return 4; }
function askMut(p){ let L=null, e=p.length; const B=p.b!==undefined?p.b:askChunk(p), hop=ASK_PACE>1&&ASK_MU>0, far=()=>Math.min(1e9,Math.log(1-aR())/ASK_LQ)|0;   /* #727: with learning the distance to the next copying error is drawn; the rate is the same */
  for(let q=hop?far():0;q<p.length;q+=hop?1+far():1) if(hop||aR()<ASK_MU){ if(L===null)L=B.slice(); const f=(aR()*4)|0, sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0); askEd(L,q,1,[(p[q]&~(15<<sh))|(v<<sh)]); }
  if(aR()<ASK_INS&&p.length<ASK_CAP){ if(L===null)L=B.slice(); const y=askSpot(e), x=aIns(), z=ASK_PAIR>0&&aR()<ASK_PAIR?[(x&~15)|1,(x&~15)|3]:[x]; askEd(L,y,0,z); e+=z.length; } if(aR()<ASK_DEL&&p.length>1){ if(L===null)L=B.slice(); askEd(L,(aR()*e)|0,1,[]); e--; }
  if(aR()<ASK_DUP){ const l=1+((aR()*Math.min(12,e))|0), f=(aR()*(e-l+1))|0; if(e+l<=ASK_CAP){ if(L===null)L=B.slice(); const x=[]; for(let q=0;q<l;q++)x.push(askAt1(L,f+q)); askEd(L,askSpot(e),0,x); e+=l; } } if(L===null)return p; const C=askChain(L), a=new Uint16Array(e); let f=0; for(const z of C){ a.set(z.o,f); f+=z.o.length; } a.b=C; return a; }
""")
r("askEval(i,aProg[from])","askEval(i)")
r("if(near){ const M=p.k!==undefined?p.k:askKeys(p); r.fill(0); if(M.c>0&&M.c<=rec){ q0=M.c; r.set(M.r); for(let k=0;k<4;k++)l[k]=lv.get(aKey(r,k*8))||0; } }",
  "if(near){ let f=0; for(const z of p.b!==undefined?p.b:askChunk(p)){ if(f>rec)break; q0=f; r.set(z.e); f+=z.o.length; } if(q0>0)for(let k=0;k<4;k++)l[k]=lv.get(aKey(r,k*8))||0; }")
r("aGen=new Uint16Array(ASK_ON?CAP:0)","aGen=new Uint32Array(ASK_ON?CAP:0)")
open(sys.argv[2],'w').write(s)
