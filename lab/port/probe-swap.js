// #601: a 12-input world's establishment and count, every 1,000 ticks, with or without TASK_SWAP. Draws nothing (reads tEv and tSeenN).
//   SEED=11 TICKS=8000 TASKS=1 TASK_N0=12 TASK_NMAX=12 [TASK_SWAP=1] node lab/port/probe-swap.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-swap-sim.js'); m.filename='/tmp/probe-swap-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){ let errs=0; const T0=Date.now();
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(t%1000===0){ let al=0; for(let i=0;i<N;i++)if(palive[i])al++;
      console.log(JSON.stringify({t,alive:al,n:tNin,seen:tSeenN,paid:tEv.paid,est:tEv.est|0,estD:tEv.estD|0,swaps:tEv.swaps|0,swapRegs:tEv.swapRegs|0,swapGround:tEv.swapGround|0,zN:tEv.zN|0,z255:tEv.z255|0,zSum:Math.round(tEv.zSum||0),vids:Array.from(tVid.slice(5,tNin)),errs,s:Math.round((Date.now()-T0)/1000)})); } } };`, '/tmp/probe-swap-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'8000',10));
