// #601: the swap state survives a save. Runs a 12-input world with TASK_SWAP=1 until it has swapped, saves the open world, resets the
// variable ids, loads, and checks the ids and every ground key come back the same.   node lab/port/swap-save-test.js
process.env.TASKS='1'; process.env.TASK_N0='12'; process.env.TASK_NMAX='12'; process.env.TASK_SWAP='1'; process.env.TASK_SWAPW='1000'; process.env.SEED=process.env.SEED||'11';
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/swap-save.js'); m.filename='/tmp/swap-save.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(){ let t=0; while((tEv.swaps|0)<2&&t<20000){ globalThis.__detMs+=5; loop(); t++; }
  if((tEv.swaps|0)<2)return {ok:false,why:'no swaps by '+t};
  const v0=Array.from(tVid), g0=Array.from(tG), a0=oSwapAt, w={}; oSave(w);
  for(let j=0;j<tVid.length;j++)tVid[j]=j; tVidNext=16; oSwapN=0; oSwapAt=0; tG.fill(0);
  oLoad(w.open); const v1=Array.from(tVid), g1=Array.from(tG);
  let gd=0, gnz=0; for(let c=0;c<g0.length;c++){ if(g0[c]!==g1[c])gd++; if(g0[c]!==0)gnz++; }
  return {ok:JSON.stringify(v0)===JSON.stringify(v1)&&gd===0&&oSwapN>0&&oSwapAt===a0, swapAt:[a0,oSwapAt], ticks:t, swaps:tEv.swaps, vids:v1.slice(5,12), groundCells:gnz, groundDiffer:gd, swapN:oSwapN}; };`, '/tmp/swap-save.js');
const r=globalThis.__T(); console.log(JSON.stringify(r)); process.exit(r.ok?0:1);
