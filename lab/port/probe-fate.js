// Where a creature's outputs go, per window: every tEv counter differenced, plus outputs a creature-tick and the share of payments
// that are new to the universe. Zero draws consumed (reads counters only).   TASKS=1 SEED=11 TASK_N0=12 TASK_NMAX=12 TICKS=4000 W=1000 node lab/port/probe-fate.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/fate-sim.js'); m.filename='/tmp/fate-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__F=function(ticks,W){ let prev={}, ps=0, ct=0; const T0=Date.now();
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} let al=0; for(let i=0;i<N;i++)if(palive[i])al++; ct+=al;
    if(t%W===0){ const d={}; for(const k in tEv){ const v=tEv[k]; if(typeof v!=='number')continue; d[k]=v-(prev[k]||0); prev[k]=v; }
      const outs=d.outs||0, r=x=>+((x||0)/Math.max(1,outs)).toFixed(3);
      console.log(JSON.stringify({t,alive:al,n:TASK_OPEN?oExport().n:5,outsPerCT:+(outs/Math.max(1,ct)).toFixed(2),newSeen:tSeenN-ps,
        share:{paid:r(d.paid),refused:r(d.refused),dirty:r(d.dirty),trivial:r(d.trivial),newOfPaid:+((tSeenN-ps)/Math.max(1,d.paid||0)).toFixed(3)},ev:d,ms:Date.now()-T0})); ps=tSeenN; ct=0; } } };`, m.filename);
globalThis.__F(parseInt(process.env.TICKS||'4000',10), parseInt(process.env.W||'1000',10));
