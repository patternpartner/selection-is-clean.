#!/usr/bin/env python3
# #773: the picture of a skill says how many steps MATTER to it, not how many lie behind it.   python3 matter.py DIR     (after out-772/tree.py)
import sys,os
D=sys.argv[1]
def ed(f,L):
    p=os.path.join(D,f); s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('engine.html',[("const ASK_TRD=4, askTrSeen=[];","""/* #773: HOW MANY OF THE STEPS BEHIND A VALUE MATTER TO IT. The steps are run on 1,024 situations (askNeedIn, fixed). Going backward, a value goes on mattering where its partner in a NAND says yes; that lets in some too many, so each one let in is turned over and what follows made again:
   it counts if the answer changes. Counted once for each different function, a thing and its opposite being one. steps: [text x, then for a NAND the places of its two makers in this list, or -1-v for input v, -99 for an empty register], oldest first, the value itself last. */
let askNeedIn=null; function askNeed(A,C){ const n=A.length, Q=32; if(askNeedIn===null){ askNeedIn=new Uint32Array(16*Q); let s=773; for(let q=0;q<askNeedIn.length;q++){ s=(s+0x6D2B79F5)>>>0; let t=s; t=Math.imul(t^(t>>>15),t|1); t^=t+Math.imul(t^(t>>>7),t|61); askNeedIn[q]=(t^(t>>>14))>>>0; } } const I=askNeedIn, V=new Uint32Array(n*Q), O=new Uint32Array(n*Q), Z=new Uint32Array(n*Q), on=new Uint8Array(n), ch=new Uint8Array(n), v=(d,q)=>d>=0?V[d*Q+q]:d===-99?0:I[(-1-d)*Q+q];
  for(let i=0;i<n;i++)for(let q=0;q<Q;q++)V[i*Q+q]=~(v(A[i],q)&v(C[i],q)); O.fill(-1,(n-1)*Q,n*Q); on[n-1]=1; const T=[]; for(let i=n-1;i>=0;i--){ if(on[i]===0)continue; T.push(i); for(let z=0;z<2;z++){ const d=z?C[i]:A[i], o=z?A[i]:C[i]; if(d<0)continue; let any=0; for(let q=0;q<Q;q++){ const w=O[i*Q+q]&(o===d?-1:v(o,q)); any|=w; O[d*Q+q]|=w; } if(any!==0)on[d]=1; } }
  const F=new Set(); for(const u of T){ if(u<n-1){ ch.fill(0,u); ch[u]=1; for(let q=0;q<Q;q++)Z[u*Q+q]=~V[u*Q+q]; for(let j=u+1;j<n;j++){ const a=A[j], c=C[j], x=a>=0&&ch[a]===1, y=c>=0&&ch[c]===1; if(!x&&!y)continue; let df=0; for(let q=0;q<Q;q++){ const w=~((x?Z[a*Q+q]:v(a,q))&(y?Z[c*Q+q]:v(c,q)))>>>0; Z[j*Q+q]=w; df|=w^V[j*Q+q]; } if(df!==0)ch[j]=1; } if(ch[n-1]===0)continue; }
    const f=V[u*Q]&1?-1:0; let h=2166136261, g=7; for(let q=0;q<Q;q++){ const w=V[u*Q+q]^f; h=Math.imul(h^w,16777619); h^=h>>>13; g=Math.imul(g^w,0x85EBCA6B); g^=g>>>15; } F.add((h>>>0)*2097152+((g>>>0)>>>11)); } return F.size; }
const ASK_TRD=4, askTrSeen=[];"""),
 ("  const S=[]; const add=(d,at)=>","""  /* the steps behind it as a list, for askNeed: who made what each NAND reads, found in one pass from the end */
  let need=0; if(top.j>=0&&n<=120000){ const A=[], C=[], wait=Array.from({length:ASK_REG},()=>[]); let left=1; wait[top.r].push(null); for(let j=top.j;j>=0&&left>0;j--){ const o=B.at(j).o; for(let q=j===top.j?top.q:o.length-1;q>=0&&left>0;q--){ const x=o[q], op=x&15, d=(x>>4)&ARM, w=wait[d]; if(op>2||w.length===0)continue; wait[d]=[]; left-=w.length; const y=op===1?A.length:-1-((x>>8)&15)%askNI;
      if(op===2){ const r=(x>>8)&ARM; for(const e of w)wait[r].push(e); left+=w.length; continue; } for(const e of w) if(e!==null)e[0][e[1]]=y; if(op===1){ A.push(-99); C.push(-99); wait[(x>>8)&ARM].push([A,y]); wait[(x>>12)&ARM].push([C,y]); left+=2; } } } const m=A.length, tu=X=>{ const a=new Int32Array(m); for(let q=0;q<m;q++)a[m-1-q]=X[q]>=0?m-1-X[q]:X[q]; return a; }; need=askNeed(tu(A),tu(C)); }
  const S=[]; const add=(d,at)=>"""),
 ("return {id,hue:id>0&&kdHu.has(id)?kdHu.get(id):200,n,deep,","return {id,hue:id>0&&kdHu.has(id)?kdHu.get(id):200,n,need,deep,")])
ed('index.html',[("X.fillText(f(T.n)+' steps behind it, '+A.m+' inputs',CW/2,ly+fs*1.45);","X.fillText('it rests on '+f(T.need||T.n)+' steps, '+A.m+' inputs',CW/2,ly+fs*1.45);   /* #773: the steps that change it, not all that lie behind it */")])
