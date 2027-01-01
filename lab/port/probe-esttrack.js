// #601c design: how many pools are tracked for establishment at a moment, by their payments so far, and which of them go on to establish.
// Sizes the saved side table (what a reload must carry so establishment survives it). Draws nothing.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 SNAP=2500 TICKS=5000 node lab/port/probe-esttrack.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-esttrack-sim.js'); m.filename='/tmp/probe-esttrack-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks,snap){ let errs=0; const snapN=new Map(); let est0=0;
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(t===snap){ let tr=0; const h={}; for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]>0){ tr++; snapN.set(tKey[T],tN[T*12]); const b=tN[T*12]>=8?'8+':String(tN[T*12]); h[b]=(h[b]||0)+1; } }
      est0=tEv.est|0; console.log(JSON.stringify({t,slots:tSlotN,tracked:tr,byPaid:h,est:est0})); }
    if(t===ticks){ const h={}; let later=0, unseen=0; for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]<0){ const s=snapN.get(tKey[T]); if(s===undefined){ unseen++; continue; } later++; const b=s>=8?'8+':String(s); h[b]=(h[b]||0)+1; } }
      console.log(JSON.stringify({t,estSinceSnap:(tEv.est|0)-est0,establishedTrackedAtSnap:later,bornAfterOrUntracked:unseen,snapPaidOfEstablished:h,errs})); } } };`, '/tmp/probe-esttrack-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'5000',10), parseInt(process.env.SNAP||'2500',10));
