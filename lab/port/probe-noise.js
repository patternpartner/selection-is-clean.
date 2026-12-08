// probe-noise.js - #542: ARE THE WORLD'S NEW FUNCTIONS STRUCTURED OR NOISE? Runs a world (read-only: wraps oSlot, draws nothing during the run)
// and records, for every function entering the payment table, how many inputs it spans (m) and its uncapped grade (oZ0V). After the run it
// grades random truth tables spanning each m with the same oSz, so the world's grades can be read against what a coin-flip table grades.
//   SEED=11 TICKS=3000 TASKS=1 TASK_N0=12 TASK_NMAX=12 [WIN=1000] node lab/port/probe-noise.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/noise-sim.js'); m.filename='/tmp/noise-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){ const WIN=+(process.env.WIN||1000); let rec={}; const out=[];
  const _os=oSlot; oSlot=function(key,mm){ const b=tSlotN; const r=_os(key,mm); if(tSlotN>b){ (rec[mm]=rec[mm]||[]).push(oZ0V); } return r; };
  const summ=(o)=>{ const s={}; for(const k in o){ const a=o[k].slice().sort((x,y)=>x-y); s[k]={n:a.length,p10:a[Math.floor(.1*(a.length-1))],p50:a[a.length>>1],p90:a[Math.floor(.9*(a.length-1))],mean:Math.round(a.reduce((x,y)=>x+y,0)/a.length)}; } return s; };
  let errs=0; for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,300)); }
    if(t%WIN===0){ out.push({t,nin:tNin,world:summ(rec)}); process.stdout.write(JSON.stringify(out[out.length-1])+String.fromCharCode(10)); rec={}; } }
  /* random tables, AFTER the run */ const R={}; const NR=+(process.env.NR||300);
  for(let mm=5;mm<=tNin;mm++){ const a=[]; for(let r=0;r<NR;r++){ const w=1<<(mm-5); for(let x=0;x<w;x++)oF[x]=(Math.random()*4294967296)|0; a.push(oSz(0,mm,false)); } (R[mm]=a); }
  process.stdout.write(JSON.stringify({random:summ(R)})+String.fromCharCode(10)); };`, m.filename);
globalThis.__P(parseInt(process.env.TICKS||'3000',10));
