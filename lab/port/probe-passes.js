// probe-passes.js - #627: at which LOOP pass do READs happen, and do outputs on later passes pay new? Patches counters into a copy of
// a wrapper around taskOpN (draws nothing): READ calls by pass (_loopIt, capped 63), OUTPUTs by pass, and new functions (tSeenN rises) by pass.
//   TASKS=1 SEED=11 TASK_N0=12 TASK_NMAX=12 TICKS=3000 node lab/port/probe-passes.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
let code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
globalThis.__PR=new Float64Array(64); globalThis.__PO=new Float64Array(64); globalThis.__PN=new Float64Array(64);
const Module=require('module'); const m=new Module('/tmp/passes-sim.js'); m.filename='/tmp/passes-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;{ const _o=taskOpN; taskOpN=function(t,src,dst,i){ const p=Math.min(63,_loopIt); if(t===3)__PR[p]++; if(t!==4)return _o(t,src,dst,i); __PO[p]++; const s0=tSeenN; const r=_o(t,src,dst,i); if(tSeenN>s0)__PN[p]++; return r; }; }
globalThis.__G=function(ticks,W){ for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(!globalThis.__e){globalThis.__e=1;console.error(String(e.stack).slice(0,300));} }
  if(t%W===0){ const r=[...__PR], o=[...__PO], n=[...__PN]; const tot=a=>a.reduce((x,y)=>x+y,0); const band=(a,lo,hi)=>a.slice(lo,hi).reduce((x,y)=>x+y,0);
    const B=[[0,1],[1,8],[8,16],[16,64]]; console.log(JSON.stringify({t, reads:B.map(([l,h])=>+(band(r,l,h)/tot(r)).toFixed(3)), outs:B.map(([l,h])=>+(band(o,l,h)/tot(o)).toFixed(3)), newPerOut:B.map(([l,h])=>+(band(n,l,h)/Math.max(1,band(o,l,h))).toFixed(3)), totals:{reads:tot(r),outs:tot(o),new:tot(n)}})); __PR.fill(0); __PO.fill(0); __PN.fill(0); } } };`, m.filename);
globalThis.__G(parseInt(process.env.TICKS||'3000',10), parseInt(process.env.W||'1000',10));
