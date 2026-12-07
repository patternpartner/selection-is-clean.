// #527: a world's births, deaths by cause, predation and mean store every EVERY ticks (counters only; draws nothing; digest unchanged).
//   SEED=1 TASKS=1 MIND=20 TASK_N0=12 TICKS=12000 [EVERY=200] node lab/port/probe-life.js  -> one JSON line per sample
const fs=require('fs'),path=require('path');const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module');const m=new Module('/tmp/plife.js');m.filename='/tmp/plife.js';m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`;(function(){ const T=+process.env.TICKS, E=+(process.env.EVERY||200); let p=null;
 for(let t=1;t<=T;t++){ globalThis.__detMs+=5; try{loop();}catch(e){}
  if(t%E===0){ let al=0,sm=0,hi=0; for(let i=0;i<N;i++)if(palive[i]){al++;sm+=pE[i];} const c={b:__cumBirths,dP:__cumDP,dA:__cumDA,dE:deathsByEscape,bR:__liveness['birth.refused']|0,pN:__preyN,pD:__preyDrain,seen:tSeenN};
   const d=p?Object.fromEntries(Object.keys(c).map(k=>[k,+(c[k]-p[k]).toFixed(3)])):c; p=c;
   console.log(JSON.stringify(Object.assign({t,al,sM:+(sm/Math.max(1,al)).toFixed(3),n:tNin},d))); } } })();`,'/tmp/plife.js');
