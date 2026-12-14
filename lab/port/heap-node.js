// Where one engine's live JS heap is allocated (V8's sampling heap profiler), after TICKS.
//   TASKS=1 SEED=11 TICKS=1500 TASK_N0=12 TASK_NMAX=12 node lab/port/heap-node.js
const fs=require('fs'), path=require('path'), inspector=require('inspector'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const s=new inspector.Session(); s.connect(); const post=(m,p)=>new Promise((r,j)=>s.post(m,p||{},(e,v)=>e?j(e):r(v)));
(async()=>{ await post('HeapProfiler.startSampling',{samplingInterval:65536});
  const Module=require('module'); const m=new Module('/tmp/heap-sim.js'); m.filename='/tmp/heap-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
  m._compile(code+`;globalThis.__M=function(ticks){ for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} } };`, m.filename);
  globalThis.__M(parseInt(process.env.TICKS||'1500',10)); if(global.gc)global.gc();
  const {profile}=await post('HeapProfiler.getSamplingProfile'); const tot={};
  (function walk(n,stack){ const f=n.callFrame, nm=(f.functionName||'(anon)')+':'+(f.lineNumber+1); let self=0; for(const sm of n.selfSize?[n.selfSize]:[])self+=sm; if(self) tot[nm]=(tot[nm]||0)+self; for(const c of n.children)walk(c); })(profile.head);
  const rows=Object.entries(tot).sort((a,b)=>b[1]-a[1]).slice(0,25); let all=0; for(const k in tot)all+=tot[k];
  console.log('live sampled MB', (all/1048576).toFixed(1), 'rss', (process.memoryUsage().rss/1048576|0), 'heap', (process.memoryUsage().heapUsed/1048576|0));
  for(const [k,v] of rows)console.log((v/1048576).toFixed(1).padStart(7), k); })();
