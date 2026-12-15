// #614: does an old creature that has moved far from where it was born find more than one that stayed? Read-only (draws nothing).
// Birth position kept per creature, carried through compaction by wrapping taskMove. New functions and creature-ticks bucketed by
// distance from birth, for creatures aged AGE0..AGE1.   TASKS=1 SEED=11 TICKS=3000 TASK_N0=12 TASK_NMAX=12 node lab/port/probe-roam.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/roam-sim.js'); m.filename='/tmp/roam-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__R=function(ticks,from,a0,a1){ const bx=new Float64Array(CAP).fill(NaN), by=new Float64Array(CAP).fill(NaN); const E=[0,10,25,50,100,200,400,1e9], K=E.length-1;
  const ct=new Float64Array(K), nw=new Float64Array(K), pay=new Float64Array(K); const _tm=taskMove; taskMove=function(w,r){ bx[w]=bx[r]; by[w]=by[r]; return _tm(w,r); };
  const bucket=i=>{ if(!(bx[i]===bx[i]))return -1; const d=Math.hypot(px[i]-bx[i],py[i]-by[i]); let k=0; while(d>=E[k+1])k++; return k; };
  let last=tSeenN, on=false; __taskOnPay=function(i){ if(!on||page[i]<a0||page[i]>=a1)return; const k=bucket(i); if(k<0)return; pay[k]++; if(tSeenN!==last)nw[k]++; last=tSeenN; };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; for(let i=0;i<N;i++) if(palive[i]&&page[i]<=1){ bx[i]=px[i]; by[i]=py[i]; }
    on=t>from; if(on) for(let i=0;i<N;i++) if(palive[i]&&page[i]>=a0&&page[i]<a1){ const k=bucket(i); if(k>=0)ct[k]++; } last=tSeenN; loop(); }
  const rows=[]; const tot=ct.reduce((a,b)=>a+b,0); for(let k=0;k<K;k++)rows.push({d:E[k]+'-'+(E[k+1]>1e8?'':E[k+1]), share:+(ct[k]/tot).toFixed(3), newPerCT:+(nw[k]/Math.max(1,ct[k])).toFixed(3), payPerCT:+(pay[k]/Math.max(1,ct[k])).toFixed(3)});
  return {W,H,rows}; };`, m.filename);
console.log(JSON.stringify(globalThis.__R(+process.env.TICKS||3000, +process.env.FROM||1000, +process.env.AGE0||160, +process.env.AGE1||400)));
