// Memory of one engine under node, at boot and after TICKS: RSS, V8 heap, and array buffers (typed arrays).
//   SEED=11 TICKS=1500 TASK_N0=12 TASK_NMAX=12 node lab/port/mem-node.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const MB=x=>Math.round(x/1048576);
const mu=()=>{ const u=process.memoryUsage(); return {rss:MB(u.rss),heapTot:MB(u.heapTotal),heap:MB(u.heapUsed),ab:MB(u.arrayBuffers),ext:MB(u.external)}; };
const m0=mu();
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/mem-sim.js'); m.filename='/tmp/mem-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__M=function(ticks,every,mu){ const out=[]; for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} if(t%every===0){ let al=0; for(let i=0;i<N;i++)if(palive[i])al++; out.push(Object.assign({t,alive:al,seen:typeof tSeenN!=='undefined'?tSeenN:0,n:(typeof TASK_OPEN!=='undefined'&&TASK_OPEN)?oExport().n:5},mu())); } } return out; };`, m.filename);
const m1=mu();
const r=globalThis.__M(parseInt(process.env.TICKS||'1500',10), parseInt(process.env.EVERY||'500',10), mu);
console.log(JSON.stringify({before:m0, boot:m1, run:r}));
