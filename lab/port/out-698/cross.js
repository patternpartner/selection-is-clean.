// #698: WHAT DOES A CHILD OF TWO PARENTS EARN? Pairs of living creatures from the top half of earners. Genotypes: both parents, two children crossed at a MATCHED point (programs aligned
// by edit distance, instruction for instruction), two crossed at UNMATCHED points (the engine's old crossoverProg), two ordinary mutants. Each genotype in two groups of C creatures, in place of random residents.
//   X=save.json SEED=1 PAIRS=10 C=10 TICKS=250 node cross.js
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'), E=process.env;
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const R0=JSON.parse(fs.readFileSync(E.X,'utf8')), store={selection_genome:R0.g,selection_pop:R0.p}; globalThis.localStorage={getItem:k=>k in store?store[k]:null,setItem(){},removeItem(){},key:()=>null,length:0};
let c=fs.readFileSync(E.INDEX||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const rep=(a,b,n0=1)=>{ const n=c.split(a).length-1; if(n!==n0)throw new Error('site '+n+' '+a.slice(0,60)); c=c.split(a).join(b); };
globalThis.__GT={g:null,pay:null,req:null};
rep("function taskBirth(i){ const o=i*4;","function taskBirth(i){ const o=i*4; if(globalThis.__GT.g!==null)globalThis.__GT.g[i]=-1;");
rep("function taskMove(w,r){ const a=w*4, b=r*4;","function taskMove(w,r){ const a=w*4, b=r*4; if(globalThis.__GT.g!==null)globalThis.__GT.g[w]=globalThis.__GT.g[r];");
rep("if(REPL_RANK)rPay(P,g);","if(REPL_RANK)rPay(P,g);{ const Q=globalThis.__GT; if(Q.g!==null&&Q.g[P]>=0)Q.pay[Q.g[P]]+=g; }",3);
rep("if(REPL_RANK)replReq.push(i);","if(REPL_RANK){ const Q=globalThis.__GT; if(Q.g!==null&&Q.req!==null&&Q.g[i]>=0)Q.req[Q.g[i]]++; replReq.push(i); }");
const M=require('module'), m=new M('/tmp/mutants-sim.js'); m.filename='/tmp/mutants-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(c+`
;globalThis.__R=function(T,seed,PAIRS,C){ let h=(seed*2654435761)>>>0; const rnd=()=>{ h=(h+0x6D2B79F5)>>>0; let t=Math.imul(h^(h>>>15),1|h); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; };
  /* 100 ticks first, every creature on its own account: the parent is drawn from the top quarter of earners */
  { const Q=globalThis.__GT; Q.g=new Int32Array(CAP).fill(-1); Q.pay=new Float64Array(CAP); for(let i=0;i<N;i++) if(palive[i])Q.g[i]=i; for(let t=1;t<=100;t++){ globalThis.__detMs+=5; loop(); } }
  const inc=[]; for(let i=0;i<N;i++) if(palive[i]&&globalThis.__GT.g[i]>=0)inc.push([globalThis.__GT.pay[globalThis.__GT.g[i]],i]); inc.sort((a,b)=>b[0]-a[0]);
  const live=[]; for(let i=0;i<N;i++) if(palive[i])live.push(i); for(let i=live.length-1;i>0;i--){ const j=Math.floor(rnd()*(i+1)); [live[i],live[j]]=[live[j],live[i]]; }
  const half=inc.slice(0,inc.length>>1).map(z=>z[1]), sig=p=>p.map(x=>x.slice(0,3).join(',')).join(';'), muts=[], geno=[], info=[]; const op=x=>x.slice(0,3).join(',');
  const align=(A,B)=>{ const n=A.length,m=B.length,D=Array.from({length:n+1},(_,i)=>new Int32Array(m+1).fill(i)); for(let j=0;j<=m;j++)D[0][j]=j; for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)D[i][j]=Math.min(D[i-1][j]+2,D[i][j-1]+2,D[i-1][j-1]+(op(A[i-1])===op(B[j-1])?0:A[i-1][0]===B[j-1][0]?1:3));
    const at=new Int32Array(n+1); let i=n,j=m; at[n]=m; while(i>0||j>0){ const c=i&&j?(op(A[i-1])===op(B[j-1])?0:A[i-1][0]===B[j-1][0]?1:3):0; if(i&&j&&D[i][j]===D[i-1][j-1]+c){ i--; j--; } else if(i&&D[i][j]===D[i-1][j]+2)i--; else j--; at[i]=j; } return at; };   /* at[i] = the place in B that matches a cut before A's instruction i */
  while(info.length<PAIRS){ const a=half[Math.floor(rnd()*half.length)], b=half[Math.floor(rnd()*half.length)]; if(a===b||sig(pProg[a])===sig(pProg[b]))continue; const A=cloneProg(pProg[a]), B=cloneProg(pProg[b]), at=align(A,B), G0=cloneGenome(pGenome[a]), cap=Math.max(A.length,G0.vmMaxInstructions||16);
    const x1=()=>{ const i=1+Math.floor(rnd()*(A.length-1)); return cloneProg(A.slice(0,i).concat(B.slice(at[i]))); }, x0=()=>{ const i=1+Math.floor(rnd()*(A.length-1)); const q=A.slice(0,i).concat(B.slice(Math.floor(rnd()*B.length))).slice(0,cap); return cloneProg(q); }; const uni=()=>{ let q=x1(), t=0; while((sig(q)===sig(A)||sig(q)===sig(B))&&t++<40)q=x1(); return q; }, mu=()=>{ let q=null,t=0; do{ q=inheritProg(A,cap); if(rnd()<.2)q[Math.floor(rnd()*q.length)][0]=taskDrawOp(); }while(sig(q)===sig(A)&&t++<200); return cloneProg(q); };
    [['A',A],['B',B],['X',uni()],['X',uni()],['U',x0()],['U',x0()],['M',mu()],['M',mu()]].forEach(([k,p])=>{ geno.push({k,pair:info.length,p,G:G0}); }); info.push([sig(A).length,at.length]); }
  for(let i=live.length-1;i>0;i--){ const j=Math.floor(rnd()*(i+1)); [live[i],live[j]]=[live[j],live[i]]; }
  const Q=globalThis.__GT, NG=geno.length*2; Q.g=new Int32Array(CAP).fill(-1); Q.pay=new Float64Array(NG); Q.req=new Float64Array(NG); const ct=new Float64Array(NG);
  for(let q=0;q<NG*C;q++){ const i=live[q], g=q%NG, e=geno[g%geno.length], G=cloneGenome(e.G); G.vmProgram=cloneProg(e.p); pGenome[i]=G; pProg[i]=G.vmProgram; Q.g[i]=g; }
  let errs=0; for(let t=1;t<=T;t++){ globalThis.__detMs+=5; for(let i=0;i<N;i++) if(palive[i]&&Q.g[i]>=0)ct[Q.g[i]]++; try{ loop(); }catch(e){ if(errs++<2)console.error(String(e.stack||e).slice(0,300)); } }
  const K=geno.length; return {errs,living:live.length,ticks:genome.totalTicks|0,g:geno.map((e,q)=>({k:e.k,pair:e.pair,len:e.p.length,f:[ct[q]?Q.pay[q]/ct[q]:0,ct[q+K]?Q.pay[q+K]/ct[q+K]:0]}))}; };`,'/tmp/mutants-sim.js');
const r=globalThis.__R(+E.TICKS||250,+E.SEED||1,+E.PAIRS||10,+E.C||10); r.save=path.basename(E.X,'.json'); r.seed=+E.SEED||1; console.log(JSON.stringify(r));
