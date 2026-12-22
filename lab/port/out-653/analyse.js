// #652: per run, structured new functions (zLo), all new sampled (zN), the count S, and ticks K, last sample minus first; then B/A per pair.
const fs=require('fs'), O='lab/port/out-653/';
function rd(R){ const f=O+R+'.jsonl'; if(!fs.existsSync(f))return null; const L=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots);
  if(L.length<2)return null; const a=L[0], b=L[L.length-1]; const sum=(r,k)=>r.slots.reduce((s,x)=>s+((x[12]&&x[12][k])||0),0);
  return {zLo:sum(b,'zLo')-sum(a,'zLo'), zQ:sum(b,'zQ')-sum(a,'zQ'), zN:sum(b,'zN')-sum(a,'zN'), zS:sum(b,'zSum')-sum(a,'zSum'), S:b.S-a.S, K:b.K-a.K, est:sum(b,'est')-sum(a,'est'), t:b.t-a.t}; }
for(const [x,y] of [['A1','B1'],['A2','B2'],['A3','B3']]){ const A=rd(x), B=rd(y);
  for(const [n,r] of [[x,A],[y,B]]) if(r) console.log(n, 'zLo',r.zLo,'zQ',r.zQ,'zN',r.zN,'grade/noise',(r.zS/r.zN/3809).toFixed(2),'S',r.S,'K',r.K,'est',r.est,'secs',r.t);
  if(A&&B) console.log('  pair',x,y,'zLo B/A',(B.zLo/A.zLo).toFixed(2),'S B/A',(B.S/A.S).toFixed(3),'K B/A',(B.K/A.K).toFixed(3)); }
