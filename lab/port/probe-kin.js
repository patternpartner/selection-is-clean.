// #616: do creatures that mostly READ their kin (parent, child, sibling) find less? Read-only (draws nothing): parent of each creature
// recorded at birth (addParticle wrapped) and carried through compaction (taskMove wrapped); every READ's neighbour (taskNeighbour
// wrapped) is classed kin or not. Per creature over each 500-tick window: kin share of its read hits, its new functions, its ticks.
//   TASKS=1 SEED=11 TICKS=3000 TASK_N0=12 TASK_NMAX=12 node lab/port/probe-kin.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/kin-sim.js'); m.filename='/tmp/kin-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__K=function(ticks,from,win){ const par=new Int32Array(CAP).fill(-1), id=new Int32Array(CAP).fill(-1); let nextId=1; const idPar=new Map();
  const kr=new Float64Array(CAP), ar=new Float64Array(CAP), nw=new Float64Array(CAP), ct=new Float64Array(CAP);
  const _ap=addParticle; addParticle=function(x,y,tv,born,pa,pb){ const r=_ap.apply(this,arguments); if(r>=0){ id[r]=nextId++; idPar.set(id[r], (pa>=0&&pa<CAP)?id[pa]:-1); kr[r]=0; ar[r]=0; nw[r]=0; ct[r]=0; } return r; };
  const _tm=taskMove; taskMove=function(w,r){ id[w]=id[r]; kr[w]=kr[r]; ar[w]=ar[r]; nw[w]=nw[r]; ct[w]=ct[r]; return _tm(w,r); };
  for(let i=0;i<N;i++){ id[i]=nextId++; idPar.set(id[i],-1); }
  const kin=(a,b)=>{ const A=id[a], B=id[b]; if(A<0||B<0)return false; const pa=idPar.get(A), pb=idPar.get(B); return pa===B||pb===A||(pa>0&&pa===pb); };
  let on=false; const _tn=taskNeighbour; taskNeighbour=function(i,s){ const a=_tn(i,s); if(on&&a>=0&&tLastE[a]===tEpoch){ ar[i]++; if(kin(i,a))kr[i]++; } return a; };
  let last=tSeenN; __taskOnPay=function(i){ if(on&&tSeenN!==last)nw[i]++; last=tSeenN; };
  const E=[0,0.25,0.5,0.75,1.01], K=4, bc=new Float64Array(K), bn=new Float64Array(K); let totR=0, totK=0;
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; on=t>from; last=tSeenN; loop(); if(on){ for(let i=0;i<N;i++) if(palive[i])ct[i]++;
      if((t-from)%win===0){ for(let i=0;i<N;i++){ if(!palive[i]||ar[i]<5)continue; const f=kr[i]/ar[i]; let k=0; while(f>=E[k+1])k++; bc[k]+=ct[i]; bn[k]+=nw[i]; totR+=ar[i]; totK+=kr[i]; }
        kr.fill(0); ar.fill(0); nw.fill(0); ct.fill(0); } } }
  const rows=[]; const tot=bc.reduce((a,b)=>a+b,0); for(let k=0;k<K;k++)rows.push({kinShare:E[k]+'-'+E[k+1], ctShare:+(bc[k]/tot).toFixed(3), newPerCT:+(bn[k]/Math.max(1,bc[k])).toFixed(3)});
  return {kinOfReads:+(totK/Math.max(1,totR)).toFixed(3), rows}; };`, m.filename);
console.log(JSON.stringify(globalThis.__K(+process.env.TICKS||3000, +process.env.FROM||1000, +process.env.WIN||500)));
