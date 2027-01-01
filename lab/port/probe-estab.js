// probe-estab.js - #543: WHAT ESTABLISHES AT THE CEILING. Read-only (wraps estRoll, the engine's own establishment counter, #537; draws
// nothing). At each 1,000-tick roll it records, for the functions born in the window that just ended (first ever paid) and for those that
// became established at this roll, the number of inputs they depend on (oC), their span (oM) and their grade (TASK_SZ, capped at 255).
//   SEED=11 TICKS=6000 TASKS=1 TASK_N0=12 TASK_NMAX=12 node lab/port/probe-estab.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/estab-sim.js'); m.filename='/tmp/estab-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){
  const hist=(a,f)=>{ const h={}; for(const x of a){ const k=f(x); h[k]=(h[k]||0)+1; } return h; };
  const zb=z=>z<=8?'<=8':z<=32?'9-32':z<=128?'33-128':z<255?'129-254':'255';
  const _er=estRoll; estRoll=function(){ const w=Math.floor(tick/1000)-1, born=[], pre=new Map();
    for(let n=0;n<tSlotN;n++){ const T=tSlots[n], b=tBW[T*12]; if(b===w+1)born.push(T); if(b>0)pre.set(T,b); }
    _er(); const est=[]; for(const [T,b] of pre) if(tBW[T*12]<0)est.push(T);
    const f=a=>({n:a.length, deps:hist(a,T=>oC[T*48]), span:hist(a,T=>oM[T*48]), grade:hist(a,T=>zb(TASK_SZ[T*48]))});
    process.stdout.write(JSON.stringify({t:tick,nin:tNin,born:f(born),est:f(est),estPays:est.map(T=>tN[T*12]).sort((x,y)=>y-x).slice(0,8)})+String.fromCharCode(10)); };
  let errs=0; for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,300)); } } };`, m.filename);
globalThis.__P(parseInt(process.env.TICKS||'6000',10));
