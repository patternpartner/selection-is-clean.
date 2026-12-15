// #612: do newborns waste their first ticks? Payments and NEW functions per creature-tick by age (page[]), read-only: the hook counts,
// draws nothing. A newborn's word file is empty (taskBirth/oBirth); #484 found junked registers cost a third of outputs at the epoch.
//   TASKS=1 SEED=11 TICKS=3000 TASK_NMAX=8 node lab/port/probe-newborn.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/nb-sim.js'); m.filename='/tmp/nb-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__NB=function(ticks,from){ const E=[0,2,5,10,20,40,80,160,320,1e9], K=E.length-1, ct=new Float64Array(K), pay=new Float64Array(K), nw=new Float64Array(K);
  const bk=a=>{ let k=0; while(a>=E[k+1])k++; return k; }; let lastSeen=tSeenN, on=false;
  __taskOnPay=function(i,T,kD){ if(!on)return; const k=bk(page[i]); pay[k]++; if(tSeenN!==lastSeen){ nw[k]++; } lastSeen=tSeenN; };
  let errs=0; const T0=Date.now(); for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; on=t>from; if(on){ for(let i=0;i<N;i++)if(palive[i])ct[bk(page[i])]++; } lastSeen=tSeenN; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,300)); } }
  const rows=[]; for(let k=0;k<K;k++)rows.push({age:E[k]+'-'+(E[k+1]>1e8?'':E[k+1]), share:+(ct[k]/ct.reduce((a,b)=>a+b,0)).toFixed(4), payPerCT:+(pay[k]/Math.max(1,ct[k])).toFixed(3), newPerCT:+(nw[k]/Math.max(1,ct[k])).toFixed(4)});
  return {rows, errs, seen:tSeenN, soma:tEv.soma|0, paid:tEv.paid, alive:(()=>{let a=0;for(let i=0;i<N;i++)if(palive[i])a++;return a;})(), ms:Date.now()-T0}; };`, m.filename);
const r=globalThis.__NB(parseInt(process.env.TICKS||'3000',10), parseInt(process.env.FROM||'1000',10));
console.log(JSON.stringify(r));
