// #592: the rule's legs '+(process.env.LEGS||'12,13,14')+' pooled (an.js pools 2-3); last sample of each leg, as an.js reads it; lowest B universe at any leg's end
const fs=require('fs'),D=__dirname+'/',K=['zN','zQ','z8','paid','income','bdN','bdH','est'],P={A:{},B:{}}; let low=1e9;
for(const a of ['A','B'])for(const L of (process.env.LEGS||"12,13,14").split(",").map(Number)){ const R=fs.readFileSync(D+a+'-leg'+L+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots&&r.slots[0][12]), b=R[R.length-1];
  for(const k of K)P[a][k]=(P[a][k]||0)+b.slots.reduce((t,x)=>t+(x[12][k]||0),0); if(a==='B')for(const x of b.slots)low=Math.min(low,x[2]); }
console.log('legs '+(process.env.LEGS||'12,13,14')+' B/A',K.map(k=>k+' '+(P.B[k]/P.A[k]).toFixed(3)).join('  '),' deep-half share',(P.B.bdH/P.B.bdN/(P.A.bdH/P.A.bdN)).toFixed(3),' lowest B at a leg end',low);
