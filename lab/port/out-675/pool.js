// Legs 2-3 pooled for #674 and #675, per arm, and today's world across the two tests (its own spread).
const fs=require('fs'),T={};
for(const d of ['674','675'])for(const a of ['A','B'])for(const L of [2,3]){ const R=fs.readFileSync(__dirname+'/../out-'+d+'/'+a+'-leg'+L+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); const b=R[R.length-1], k=d+a; T[k]=T[k]||{};
  for(const q of ['zN','zQ','est','paid','outs'])T[k][q]=(T[k][q]||0)+b.slots.reduce((s,x)=>s+(x[12][q]||0),0);
  T[k].u=(T[k].u||[]); b.slots.forEach((x,i)=>{T[k].u[i]=(T[k].u[i]||0)+(x[12].zQ||0)/1e6;}); }
const rat=(x,y)=>['zN','zQ','est','paid','outs'].map(q=>q+' '+(T[x][q]/T[y][q]).toFixed(3)).join('  ');
console.log('#674 strangers/base ',rat('674B','674A')); console.log('#675 partner/base   ',rat('675B','675A')); console.log('base #675/base #674 ',rat('675A','674A'));
for(const k in T)console.log(k,'deep per universe (M)',T[k].u.map(v=>v.toFixed(0)).join(' '),' share of new that is deep',(T[k].zQ/T[k].zN).toFixed(3));
