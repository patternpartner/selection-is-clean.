# #745: A CHILD OF TWO RELATIVES. python3 merge.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askPick(m){ let b=-1;","""/* #745: TWO PARENTS WITHOUT CHROMOSOMES. A region's circuits come from one ancestor a handful of generations back (out-745/lineage.js), so what one creature finds is lost with it unless its circuit is the one that takes over. Relatives differ mostly in their last places: a child (one in 1/TASK_ASKMERGE)
   has the ablest's circuit with what the second ablest put into its own last places since they parted, each where it stands. Read side by side: what both have once, then what only the one has, then the other. No draw is made when it is off */
const ASK_MERGE=__tk('__TASK_ASKMERGE',.5), ASK_MGL=Math.max(16,__tk('__TASK_ASKMGL',256)|0), askMt=new Uint16Array(ASK_ON&&ASK_MERGE>0?(ASK_MGL+1)*(ASK_MGL+1):0); let askSec=-1; const askMg=globalThis.__askMg=[0,0,0,0];
function askMerge(p,s){ const A=p.b!==undefined?p.b:askChunk(p), B=s.b!==undefined?s.b:askChunk(s); askMg[0]++; let f=0; while(f<A.length&&f<B.length&&(A[f]===B[f]||askSameO(A[f].o,B[f].o)))f++; const cut=(X,L)=>{ let n=0; for(let q=f;q<X.length;q++){ n+=X[q].o.length; if(n>L)return null; } const o=new Uint16Array(n); n=0; for(let q=f;q<X.length;q++){ o.set(X[q].o,n); n+=X[q].o.length; } return o; }, a=cut(A,ASK_MGL), b=a===null?null:cut(B,ASK_MGL); if(b===null){ askMg[1]++; return p; }
  const n=a.length, m=b.length, w=m+1, T=askMt; for(let y=0;y<=m;y++)T[n*w+y]=0; for(let q=0;q<n;q++)T[q*w+m]=0; for(let x=n-1;x>=0;x--)for(let y=m-1;y>=0;y--)T[x*w+y]=a[x]===b[y]?T[(x+1)*w+y+1]+1:Math.max(T[(x+1)*w+y],T[x*w+y+1]); const o=[]; let x=0, y=0; while(x<n||y<m){ if(x<n&&y<m&&a[x]===b[y]){ o.push(a[x]); x++; y++; } else if(x<n&&(y>=m||T[(x+1)*w+y]>=T[x*w+y+1]))o.push(a[x++]); else o.push(b[y++]); }
  if(o.length===n||p.length-n+o.length>ASK_CAP){ askMg[2]++; return p; } askMg[3]+=o.length-n; const L=A.slice(0,f); for(let q=0;q<o.length;q+=ASK_BL)L.push(Uint16Array.from(o.slice(q,q+ASK_BL))); const c={length:p.length-n+o.length,b:askChain(L,A),raw:null,k:null,u:p,f:0}; c.f=askF; return c; }
function askSameO(a,b){ if(a===b)return true; if(a.length!==b.length)return false; for(let q=0;q<a.length;q++) if(a[q]!==b[q])return false; return true; }
function askPick(m){ askSec=-1; const b=askPick1(m); if(ASK_MERGE<=0||b<0)return b; let c=-1; for(let q=0,t=0;q<ASK_SEX&&t<ASK_TRY;t++){ const i=rAll[(aR()*m)|0]; if(!palive[i]||aRg[i]!==aRg[b]||aProg[i]===aProg[b]||aProg[i]===null)continue; q++; if(c<0||aSum[i]>aSum[c])c=i; } askSec=c; return b; }
function askPick1(m){ let b=-1;""")
r("function askPick(m){ askSec=-1;","function askKid(a){ const p=aProg[a], s=askSec; askSec=-1; if(ASK_MERGE<=0||s<0||aProg[s]===null||aR()>=ASK_MERGE)return askMut(p); const p0=askMerge(p,aProg[s]), q=askMut(p0); if(p0!==p&&q!==p0&&q.u===p0){ q.u=p0.u; if(p0.f<q.f)q.f=p0.f; } return q; }\nfunction askPick(m){ askSec=-1;")
r("const q=askMut(aProg[from]);","const q=askKid(from);"); r("const q=askMut(aProg[pa]);","const q=askKid(pa);")
r("for(let t=0;t<400&&open<ASK_OPEN&&al>0;t++)","for(let t=0;t<ASK_TRIES&&open<ASK_OPEN&&al>0;t++)"); r("let askSec=-1;","let askSec=-1; const ASK_TRIES=Math.max(1,__tk('__TASK_ASKTRIES',1600)|0);")
r("__tk('__TASK_ASKOPEN',1024)","__tk('__TASK_ASKOPEN',4096)"); r("__tk('__TASK_ASKNEARK',8)","__tk('__TASK_ASKNEARK',3)")
open(sys.argv[2],'w').write(s)
