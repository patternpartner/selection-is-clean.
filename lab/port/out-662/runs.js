// #662: how often does a creature run its own program? runs per creature-tick, the tick-rate genes, and why runs are skipped.
// SEED= TICKS= [TASKS=1 ...] node lab/port/out-662/runs.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/r662.js'); m.filename='/tmp/r662.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__D=function(ticks){ let ct=0, r0=tEv.runs, sk0=__tickSkips; const EV=+(process.env.EVERY||1000);
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; let al=0; for(let i=0;i<N;i++)if(palive[i])al++; ct+=al; try{loop();}catch(e){}
    if(t%EV===0){ const H={}; let n0=0; for(let i=0;i<N;i++)if(palive[i]){ const r=tickRateOf(pGenome[i]); H[r]=(H[r]||0)+1; const p=pProg[i]||[]; if(!p.length)n0++; }
      console.log(JSON.stringify({t,alive:al,runsPerCT:+((tEv.runs-r0)/ct).toFixed(3),skipsPerCT:+((__tickSkips-sk0)/ct).toFixed(3),rates:H,emptyProg:n0,stime:__STIME,n:(typeof TASK_OPEN!=='undefined'&&TASK_OPEN)?oExport().n:5})); ct=0; r0=tEv.runs; sk0=__tickSkips; } } };
`,'/tmp/r662.js');
globalThis.__D(parseInt(process.env.TICKS||'3000',10));
