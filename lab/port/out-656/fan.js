// #656 design pair: per leg, per arm, from the last full sample of the leg: zLo, zQ, zN, zRef, S, K summed over universes (slot ev since boot)
const fs=require('fs');
for(let L=1;L<=8;L++) for(const a of ['A','B']){ const f=`${a}-leg${L}.jsonl`; if(!fs.existsSync(f))continue;
  const R=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); if(!R.length){console.log(a,L,'no full sample');continue;}
  const b=R[R.length-1], sum=k=>b.slots.reduce((s,x)=>s+((x[12]&&x[12][k])||0),0);
  console.log(`leg ${L} ${a} t ${b.t} S ${(b.S/1e6).toFixed(1)}M K ${b.K} zLo ${(sum('zLo')/1e6).toFixed(1)}M zQ ${(sum('zQ')/1e6).toFixed(1)}M zN ${(sum('zN')/1e6).toFixed(1)}M share ${(sum('zLo')/Math.max(1,sum('zN'))).toFixed(3)} zRef ${(sum('zRef')/1e6).toFixed(1)}M n ${b.slots.map(x=>x[10]).join('')} alive ${b.slots.map(x=>x[2]).join(',')}`); }
