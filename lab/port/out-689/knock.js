// #689: WHICH INSTRUCTIONS DO ANYTHING? One living creature (drawn from the top quarter of earners) is the parent. Genotype q is the parent with
// instruction q replaced by COPY(0,0): a register copied onto itself, which takes a step and changes nothing, so running time is equal. C creatures each,
// in place of random residents, beside NN groups of unchanged copies (the null). Reads income per creature-tick, and how often each asks for a birth.
//   X=save.json SEED=1 TICKS=250 node knock.js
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
;globalThis.__R=function(T,seed,NN,C){ let h=(seed*2654435761)>>>0; const rnd=()=>{ h=(h+0x6D2B79F5)>>>0; let t=Math.imul(h^(h>>>15),1|h); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; };
  /* 100 ticks first, every creature on its own account: the parent is drawn from the top quarter of earners */
  { const Q=globalThis.__GT; Q.g=new Int32Array(CAP).fill(-1); Q.pay=new Float64Array(CAP); for(let i=0;i<N;i++) if(palive[i])Q.g[i]=i; for(let t=1;t<=100;t++){ globalThis.__detMs+=5; loop(); } }
  const inc=[]; for(let i=0;i<N;i++) if(palive[i]&&globalThis.__GT.g[i]>=0)inc.push([globalThis.__GT.pay[globalThis.__GT.g[i]],i]); inc.sort((a,b)=>b[0]-a[0]); const PAR=inc[Math.floor(rnd()*inc.length/4)][1];
  const live=[]; for(let i=0;i<N;i++) if(palive[i]&&i!==PAR)live.push(i); for(let i=live.length-1;i>0;i--){ const j=Math.floor(rnd()*(i+1)); [live[i],live[j]]=[live[j],live[i]]; }
  live.unshift(PAR); const par=PAR, P0=cloneProg(pProg[par]), G0=cloneGenome(pGenome[par]), cap=Math.max(P0.length,G0.vmMaxInstructions||16), sig=p=>p.map(x=>x.slice(0,3).join(',')).join(';'), s0=sig(P0);
  const muts=[], NM=P0.length; for(let q=0;q<NM;q++){ const p=cloneProg(P0); p[q]=[TASK_OP0+2,0,0,0]; muts.push(p); }
  const Q=globalThis.__GT, NG=NM+NN; Q.g=new Int32Array(CAP).fill(-1); Q.pay=new Float64Array(NG); Q.req=new Float64Array(NG); const ct=new Float64Array(NG);
  for(let q=0;q<NG*C;q++){ const i=live[1+q], g=q%NG, G=cloneGenome(G0); G.vmProgram=cloneProg(g<NM?muts[g]:P0); pGenome[i]=G; pProg[i]=G.vmProgram; Q.g[i]=g; }
  let errs=0; for(let t=1;t<=T;t++){ globalThis.__detMs+=5; for(let i=0;i<N;i++) if(palive[i]&&Q.g[i]>=0)ct[Q.g[i]]++; try{ loop(); }catch(e){ if(errs++<2)console.error(String(e.stack||e).slice(0,300)); } }
  const f=[...Array(NG).keys()].map(g=>ct[g]?Q.pay[g]/ct[g]:0); const rq=[...Array(NG).keys()].map(g=>ct[g]?Q.req[g]/ct[g]:0); return {f,rq,NM,prog:P0.map(x=>x.slice(0,3)),cap,len:P0.length,ticks:genome.totalTicks|0,living:live.length,errs}; };`,'/tmp/mutants-sim.js');
const NN=+E.NN||12, C=+E.C||20, r=globalThis.__R(+E.TICKS||250,+E.SEED||1,NN,C), NM=r.NM, mean=a=>a.reduce((s,x)=>s+x,0)/a.length; const nul=r.f.slice(NM), mu=mean(nul), sd=Math.sqrt(nul.reduce((s,x)=>s+(x-mu)**2,0)/(NN-1))/mu, rq=mean(r.rq.slice(NM));
const w=r.f.slice(0,NM).map(x=>+(x/mu).toFixed(3)), q=r.rq.slice(0,NM).map(x=>+(x/(rq||1)).toFixed(3));
console.log(JSON.stringify({save:path.basename(E.X,'.json'),seed:+E.SEED||1,ticks:r.ticks,len:r.len,cap:r.cap,living:r.living,parentIncome:+mu.toFixed(4),nullSd:+sd.toFixed(3),nullMin:+(Math.min(...nul)/mu).toFixed(3),income10:w.filter(x=>x<.9).length,income50:w.filter(x=>x<.5).length,birthOnly:w.filter((x,i)=>x>=.9&&q[i]<.5).length,gain:w.filter(x=>x>1.1).length,w,q,prog:r.prog,errs:r.errs}));
