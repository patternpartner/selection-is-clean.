// #635: WOULD MOVING STEPS TO THE PRODUCTIVE PAY? Every creature's run ends at the step allowance (#634), so compute is spread evenly.
// If recent income (rScore, the EMA that REPL_RANK ranks births by) predicts who finds NEW functions next, giving the high earners more of
// a fixed total of steps should find more at the same cost. After each compaction (tick%45==0; slots are stable until the next), creatures
// are split into income quartiles; over the next 44 ticks each new function (seen5Add true, attributed in __taskOnPay) is credited to its
// payee's quartile. Identity is checked by birth tick (tick - page). Newborns of the window are their own class. Draws nothing.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=3000 node lab/port/probe-alloc.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-alloc-sim.js'); m.filename='/tmp/probe-alloc-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks,from,every){ let errs=0, flag=0; const q=new Int8Array(CAP).fill(-1), bt=new Float64Array(CAP), qn=[0,0,0,0], acc=[0,0,0,0,0], accP=[0,0,0,0,0], cnt=[0,0,0,0];
  let zeroShare=0, zeroN=0, win=0;
  const _add=seen5Add; seen5Add=function(F){ const r=_add(F); if(r)flag=1; return r; };
  __taskOnPay=function(i,T,kD){ const isNew=flag; flag=0; if(tick<from)return; const c=(q[i]>=0&&Math.abs(bt[i]-(tick-page[i]))<=1)?q[i]:4; accP[c]++; if(isNew)acc[c]++; };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(tick%45===0&&tick>=from){ const ids=[], sc=[]; for(let i=0;i<N;i++){ q[i]=-1; if(!palive[i])continue; ids.push(i); sc.push(rScore(i)); }
      const ord=ids.map((x,k)=>k).sort((a,b)=>sc[a]-sc[b]); const n=ord.length; let z=0;
      for(let r=0;r<n;r++){ const k=ord[r], i=ids[k], c=Math.min(3,Math.floor(4*r/n)); q[i]=3-c; bt[i]=tick-page[i]; cnt[3-c]++; if(sc[k]<=0)z++; } zeroShare+=z/Math.max(1,n); win++; }
    if(tick%every===0&&tick>=from){ const tot=acc.reduce((a,b)=>a+b,0), totP=accP.reduce((a,b)=>a+b,0);
      console.log(JSON.stringify({t:tick,n:TASK_OPEN?tNin:5,alive:N,newByQuartile_top_to_bottom_born:acc.map(x=>+(x/Math.max(1,tot)).toFixed(3)),
        paysByQuartile:accP.map(x=>+(x/Math.max(1,totP)).toFixed(3)),newPerPay:acc.map((x,k)=>+(x/Math.max(1,accP[k])).toFixed(3)),zeroIncomeShare:+(zeroShare/Math.max(1,win)).toFixed(3),totNew:tot,errs}));
      for(let k=0;k<5;k++){acc[k]=0;accP[k]=0;} zeroShare=0; win=0; } } };`, '/tmp/probe-alloc-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'3000',10), parseInt(process.env.FROM||'1000',10), parseInt(process.env.EVERY||'500',10));
