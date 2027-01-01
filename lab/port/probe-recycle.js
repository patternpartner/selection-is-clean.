// #601f: how much of "establishment" is a function the universe had found before? The lifetime set is bounded (TASK_SEENMAX, two
// generations), so a function unpaid for about two generations is forgotten, and if re-found it counts as first found and can establish
// again. A shadow map of every function's first payment (unbounded, in the probe) says which establishments are re-finds. Draws nothing.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=8000 [TASK_SEENMAX=...] node lab/port/probe-recycle.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-recycle-sim.js'); m.filename='/tmp/probe-recycle-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){ let errs=0; const first=new Map(), done=new Set(); let fresh=0, re=0, reD=0, freshD=0, rot=0, wasOld=false;
  __taskOnPay=function(i,T,kD){ const k=tKey[T]; if(!first.has(k))first.set(k,tick); };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(tSet5Old!==null&&!wasOld){ wasOld=true; } 
    if(tick%1000===1){ let wf=0, wr=0;
      for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]>=0)continue; const k=tKey[T]; if(done.has(k))continue; done.add(k);
        const bw=-tBW[T*12]-1, f=first.get(k); const isRe=f!==undefined&&f<bw*1000; if(isRe){ re++; wr++; if(TASK_SZ[T*48]>8)reD++; } else { fresh++; wf++; if(TASK_SZ[T*48]>8)freshD++; } }
      console.log(JSON.stringify({t:tick,est:tEv.est|0,fresh,re,freshD,reD,winFresh:wf,winRe:wr,seen:tSeenN,rotated:tSet5Old!==null,shadow:first.size,errs})); } } };`, '/tmp/probe-recycle-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'8000',10));
