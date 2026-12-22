// #634: HOW OFTEN DOES THE STEP ALLOWANCE CUT A CREATURE'S OWN RUN SHORT? Per window: runs, the share cut by the cap (TASK_STEPX x program
// length), mean steps a run, outputs a creature-tick. Counters only (tEv.runs/steps/capped), no draws.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=3000 EVERY=500 node lab/port/probe-stepcap.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-stepcap-sim.js'); m.filename='/tmp/probe-stepcap-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks,every){ let errs=0, p={runs:0,steps:0,capped:0,outs:0,paid:0,seen:tSeenN}, ct=0;
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    let al=0; for(let i=0;i<N;i++)if(palive[i])al++; ct+=al;
    if(tick%every===0){ const r=tEv.runs-p.runs; let L=0; for(let i=0;i<N;i++)if(palive[i])L+=(pProg[i]||[]).length;
      console.log(JSON.stringify({t:tick,n:TASK_OPEN?tNin:5,alive:al,len:+(L/Math.max(1,al)).toFixed(1),runs:r,cappedFrac:+((tEv.capped-p.capped)/Math.max(1,r)).toFixed(4),
        stepsPerRun:+((tEv.steps-p.steps)/Math.max(1,r)).toFixed(1),outsPerCT:+((tEv.outs-p.outs)/Math.max(1,ct)).toFixed(2),newPerTick:Math.round((tSeenN-p.seen)/every),errs}));
      p={runs:tEv.runs,steps:tEv.steps,capped:tEv.capped,outs:tEv.outs,paid:tEv.paid,seen:tSeenN}; ct=0; } } };`, '/tmp/probe-stepcap-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'3000',10), parseInt(process.env.EVERY||'500',10));
