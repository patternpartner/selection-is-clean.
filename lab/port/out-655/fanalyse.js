// #655 field set: per run zLo, zN, S, K, mean inputs held at the last sample; B/A per pair against the registered rule.
const fs=require('fs'), O='lab/port/out-655/';
function rd(R){ const f=O+R+'.jsonl'; if(!fs.existsSync(f))return null; const L=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots);
  if(L.length<2)return null; const a=L[0], b=L[L.length-1]; const sum=(r,k)=>r.slots.reduce((s,x)=>s+((x[12]&&x[12][k])||0),0);
  const ns=b.slots.map(x=>x[10]).filter(v=>v!=null), n=ns.reduce((s,v)=>s+v,0)/Math.max(1,ns.length);
  return {zLo:sum(b,'zLo')-sum(a,'zLo'), zN:sum(b,'zN')-sum(a,'zN'), S:b.S-a.S, K:b.K-a.K, n, U:ns.length, t:b.t-a.t}; }
let pass=0, guard=0, k=0;
for(const [x,y] of [['A1','B1'],['A2','B2'],['A3','B3']]){ const A=rd(x), B=rd(y);
  for(const [nm,r] of [[x,A],[y,B]]) if(r) console.log(nm,'zLo',r.zLo,'zN',r.zN,'share',(r.zLo/Math.max(1,r.zN)).toFixed(3),'S',r.S,'K',r.K,'inputs',r.n.toFixed(2),'U',r.U,'secs',r.t);
  if(A&&B){ k++; const z=B.zLo/A.zLo, g=B.n/A.n; if(z>=1.5)pass++; if(g>=0.9)guard++; console.log('  pair',x,y,'zLo B/A',z.toFixed(2),'S B/A',(B.S/A.S).toFixed(3),'K B/A',(B.K/A.K).toFixed(3),'inputs B/A',g.toFixed(3)); } }
console.log('pairs',k,'zLo>=1.5:',pass,'inputs guard>=0.9:',guard, k===3?(pass===3&&guard===3?'SHIP':'NO CHANGE'):'(incomplete)');
