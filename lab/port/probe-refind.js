// #618: how much of what a universe counts as NEW is a function its bounded lifetime set (TASK_SEENMAX, two generations, #503) forgot?
// seen5Add wrapped: every key it calls new is checked against an exact shadow set of every key ever counted. Read-only, draws nothing.
//   TASKS=1 SEED=12 TICKS=4500 TASK_N0=12 TASK_NMAX=12 node lab/port/probe-refind.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/refind-sim.js'); m.filename='/tmp/refind-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__F=function(ticks,win){ const sh=new Set(); let nw=0, re=0, reLow=0, nwLow=0, cur=-1; const out=[];
  const _s=seen5Add; seen5Add=function(F){ const r=_s(F); if(r){ const low=(cur>=0&&TASK_SZ[cur]<=8); if(sh.has(F)){ re++; if(low)reLow++; } else { sh.add(F); nw++; if(low)nwLow++; } } return r; };
  const _os=oSlot; oSlot=function(k,mm){ const T=_os(k,mm); cur=T; return T; };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; loop(); if(t%win===0){ out.push({t, counted:nw+re, refound:re, refoundShare:+(re/Math.max(1,nw+re)).toFixed(3), refoundGrade8orLess:+(reLow/Math.max(1,re)).toFixed(3), trulyNewGrade8orLess:+(nwLow/Math.max(1,nw)).toFixed(3), distinctSoFar:sh.size}); nw=0; re=0; reLow=0; nwLow=0; } }
  return out; };`, m.filename);
for(const r of globalThis.__F(+process.env.TICKS||4500, +process.env.WIN||500)) console.log(JSON.stringify(r));
