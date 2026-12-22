// #584 (#656's night pair, out-656/PREREG-night.md): per leg of each arm (out-phone/A.jsonl and B.jsonl, default p656A p656B):
// ticks within the leg (per-minute K, last less first, scaled by n/(n-1) to the leg), S (sum of n - boot, unwrapped), zQ, zLo (sums of
// each leg's ev since boot), alive at the final read, inputs held, and slot 14 (the cosmos's trial, for the collapse note in #658).
// Then the registered rule on legs 18-20 pooled: zQ B/A per tick and per real minute (equal leg lengths, so per leg), S B/A per minute.
//   node lab/port/an-656night.js [A] [B]
const fs=require('fs'),D=__dirname+'/out-phone/',u32=x=>{x=+x||0;return x<0?x+4294967296:x;};
function read(N){const legs={};if(!fs.existsSync(D+N+'.jsonl'))return legs;
 for(const l of fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n')){let r;try{r=JSON.parse(l)}catch(e){continue}if(!r.leg)continue;
  const g=legs[r.leg]=legs[r.leg]||{K:[],N:[],fin:null};if(r.K!==undefined&&!r.slots){g.K.push(r.K);g.N.push(r.N);}if(r.slots)g.fin=r;}
 const out={};for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const g=legs[l],f=g.fin;if(!f)continue;
  const n=g.K.length,K=n>1?(g.K[n-1]-g.K[0])*n/(n-1):0,ev=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0);
  const S=f.slots.reduce((a,s)=>a+u32(s[3])-u32(s[4]),0);
  out[l]={K,S,zQ:ev('zQ'),zLo:ev('zLo'),alive:f.slots.map(s=>s[2]),inp:f.slots.map(s=>s[10]),minN:Math.min(...g.N),
   trial:f.slots.map(s=>{const t=s[14]||{};return 'bec '+t.bec+(t.trial?' '+JSON.stringify(t.trial).slice(0,60):'');})};}
 return out;}
const A=process.argv[2]||'p656A',B=process.argv[3]||'p656B',a=read(A),b=read(B),M=x=>(x/1e6).toFixed(1)+'M';
for(const [nm,r] of [[A,a],[B,b]]){console.log('---',nm);for(const l in r){const x=r[l];
 console.log('leg',l,'K',Math.round(x.K),'S',M(x.S),'zQ',M(x.zQ),'zLo',M(x.zLo),'zQ/tick',Math.round(x.zQ/Math.max(1,x.K)),'alive',x.alive.join('/'),'minN',x.minN,'inputs',x.inp.join('/'),'trial',x.trial.join(' | '));}}
const L=[18,19,20].filter(l=>a[l]&&b[l]);
if(L.length){const s=(r,k)=>L.reduce((t,l)=>t+r[l][k],0);
 const qt=(s(b,'zQ')/s(b,'K'))/(s(a,'zQ')/s(a,'K')),qm=s(b,'zQ')/s(a,'zQ'),sm=s(b,'S')/s(a,'S');
 console.log('legs',L.join(','),'zQ B/A per tick',qt.toFixed(3),'per minute',qm.toFixed(3),'(primary: both >= 1.5)','S B/A per minute',sm.toFixed(3),'(guard >= 0.8)');}
