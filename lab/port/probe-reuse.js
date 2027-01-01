// #617: IS ANYTHING DEEP REUSED? For every NEW function paid, the components its register was built from (tK: the pools of the words
// it read and combined) each get one use. Per 500-tick window: how concentrated reuse is, and the grade (TASK_SZ, capped 255) and inputs
// (oC) of the most-reused components. Read-only: the payment hook counts, nothing drawn.
//   TASKS=1 SEED=11 TICKS=4000 TASK_N0=12 TASK_NMAX=12 node lab/port/probe-reuse.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/reuse-sim.js'); m.filename='/tmp/reuse-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__U=function(ticks,win){ const use=new Float64Array(TASK_NF); let last=tSeenN, nNew=0, nComp=0, nBuilt=0; const out=[];
  __taskOnPay=function(i,T,kD){ if(tSeenN===last)return; last=tSeenN; nNew++; let any=false; for(let q=0;q<4;q++){ const k=tK[kD*4+q]; if(k>=0&&k!==T){ use[k]++; nComp++; any=true; } } if(any)nBuilt++; };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; last=tSeenN; loop(); if(t%win===0){
      const idx=[]; let tot=0, n=0; for(let k=0;k<TASK_NF;k++) if(use[k]>0){ idx.push(k); tot+=use[k]; n++; } idx.sort((a,b)=>use[b]-use[a]);
      const top=idx.slice(0,100), share=a=>{ let s=0; for(const k of a)s+=use[k]; return +(s/Math.max(1,tot)).toFixed(3); };
      const gz=a=>{ const g=a.map(k=>TASK_SZ[k*48]).sort((x,y)=>x-y); return g.length?g[g.length>>1]:0; }, gi=a=>{ const g=a.map(k=>oC?oC[k*48]:0).sort((x,y)=>x-y); return g.length?g[g.length>>1]:0; };
      let wz=0; for(const k of idx)wz+=use[k]*TASK_SZ[k*48];   /* use-weighted mean grade of components */
      const deepUse=idx.filter(k=>TASK_SZ[k*48]>=17); let du=0; for(const k of deepUse)du+=use[k];
      out.push({t, n:tNin, newFns:nNew, builtOnComp:+(nBuilt/Math.max(1,nNew)).toFixed(3), compsUsed:n, usesPerComp:+(tot/Math.max(1,n)).toFixed(2), top100share:share(top), top10share:share(idx.slice(0,10)),
        maxUses:idx.length?use[idx[0]]:0, top100medianGrade:gz(top), allMedianGrade:gz(idx), top100medianInputs:gi(top), useWeightedGrade:+(wz/Math.max(1,tot)).toFixed(1), shareOfUsesGrade17plus:+(du/Math.max(1,tot)).toFixed(3),
        top5:idx.slice(0,5).map(k=>[use[k],TASK_SZ[k*48],oC?oC[k*48]:0])});
      use.fill(0); nNew=0; nComp=0; nBuilt=0; } }
  return out; };`, m.filename);
for(const r of globalThis.__U(+process.env.TICKS||4000, +process.env.WIN||500)) console.log(JSON.stringify(r));
