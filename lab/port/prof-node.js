// #603: where a node world's tick goes, after a warm-up. Loads the engine as digest.js does, runs WARM ticks, then profiles PROF ticks
// with the inspector and prints self time by function (top 30) and the ms per tick of both stretches. Draws nothing the world does not.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 WARM=2500 PROF=500 node lab/port/prof-node.js
const fs=require('fs'), path=require('path'), inspector=require('inspector'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/prof-node-sim.js'); m.filename='/tmp/prof-node-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__STEP=function(n){ let errs=0; for(let t=0;t<n;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); } } return errs; };
globalThis.__ALIVE=function(){ let a=0; for(let i=0;i<N;i++)if(palive[i])a++; return a; };`, m.filename);
const WARM=+(process.env.WARM||2500), PROF=+(process.env.PROF||500);
let t0=Date.now(); globalThis.__STEP(WARM); const warmMs=Date.now()-t0;
const s=new inspector.Session(); s.connect();
s.post('Profiler.enable',()=>s.post('Profiler.setSamplingInterval',{interval:200},()=>s.post('Profiler.start',()=>{
  const t1=Date.now(); globalThis.__STEP(PROF); const profMs=Date.now()-t1;
  s.post('Profiler.stop',(err,{profile})=>{
    const self=new Map(), byId=new Map(); for(const n of profile.nodes)byId.set(n.id,n);
    const dt=profile.timeDeltas, smp=profile.samples; let tot=0;
    for(let k=0;k<smp.length;k++){ const n=byId.get(smp[k]); const d=dt[k]||0; tot+=d; const cf=n.callFrame; const key=(cf.functionName||'(anon)')+':'+(cf.lineNumber+1);
      self.set(key,(self.get(key)||0)+d); }
    const top=[...self.entries()].sort((a,b)=>b[1]-a[1]).slice(0,30).map(([k,v])=>[k,+(100*v/tot).toFixed(1)]);
    if(process.env.OUT)fs.writeFileSync(process.env.OUT,JSON.stringify(profile));
    if(process.env.LINES){ const want=process.env.LINES.split(','), lt=new Map(); let lsum=0;   /* LINES=taskOpN,oSlot: ticks per source line inside those functions (positionTicks) */
      for(const n of profile.nodes){ if(!want.includes(n.callFrame.functionName)||!n.positionTicks)continue; for(const p of n.positionTicks){ const k=n.callFrame.functionName+':'+p.line; lt.set(k,(lt.get(k)||0)+p.ticks); lsum+=p.ticks; } }
      console.log(JSON.stringify([...lt.entries()].sort((a,b)=>b[1]-a[1]).slice(0,25).map(([k,v])=>[k,+(100*v/Math.max(1,lsum)).toFixed(1)]))); }
    console.log(JSON.stringify({warmMsPerTick:+(warmMs/WARM).toFixed(2),profMsPerTick:+(profMs/PROF).toFixed(2),alive:globalThis.__ALIVE(),top},null,0));
  });
})));
