// #586: per leg of a phone night with TASK_BPROBE on (out-phone/NAME.jsonl): the building ruler's shares (#671: deep bdH*256/(2*bdN),
// all bH*256/(2*bN)), with S (unwrapped), zQ, zLo, ticks within the leg, alive, inputs and the slot-14 trial. Then line 1 (legs 18-20
// against legs 3-5) and the zQ-per-tick guard.   node lab/port/an-586night.js [pbp]
const fs=require('fs'),D=__dirname+'/out-phone/',N=process.argv[2]||'pbp',u32=x=>{x=+x||0;return x<0?x+4294967296:x;};
const legs={};for(const l of fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n')){let r;try{r=JSON.parse(l)}catch(e){continue}if(!r.leg)continue;
 const g=legs[r.leg]=legs[r.leg]||{K:[],fin:null};if(r.K!==undefined&&!r.slots)g.K.push(r.K);if(r.slots)g.fin=r;}
const out={};for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const g=legs[l],f=g.fin;if(!f)continue;
 const n=g.K.length,K=n>1?(g.K[n-1]-g.K[0])*n/(n-1):0,ev=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0);
 const x=out[l]={K,S:f.slots.reduce((a,s)=>a+u32(s[3])-u32(s[4]),0),zQ:ev('zQ'),zLo:ev('zLo'),bN:ev('bN'),bH:ev('bH'),bdN:ev('bdN'),bdH:ev('bdH'),est:ev('est'),
  alive:f.slots.map(s=>s[2]),inp:f.slots.map(s=>s[10]),trial:f.slots.map(s=>{const t=s[14]||{};return 'bec '+t.bec+(t.trial?' '+JSON.stringify(t.trial).slice(0,50):'');})};
 const sh=(h,m)=>m?(h*256/(2*m)).toFixed(3):'-';
 console.log('leg',l,'K',Math.round(K),'deepShare',sh(x.bdH,x.bdN),'(bdN',x.bdN+')','allShare',sh(x.bH,x.bN),'(bN',x.bN+')','S',(x.S/1e6).toFixed(1)+'M','zQ',(x.zQ/1e6).toFixed(1)+'M','zQ/tick',Math.round(x.zQ/Math.max(1,K)),
  'alive',x.alive.join('/'),'inputs',x.inp.join('/'),'trial',x.trial.join(' | '));}
const pool=(L,a,b)=>{let h=0,m=0;for(const l of L)if(out[l]){h+=out[l][a];m+=out[l][b];}return m?h*256/(2*m):NaN;};
const late=[18,19,20].filter(l=>out[l]),early=[3,4,5].filter(l=>out[l]);
if(late.length&&early.length){const r=pool(late,'bdH','bdN')/pool(early,'bdH','bdN'),zt=L=>L.reduce((a,l)=>a+out[l].zQ,0)/L.reduce((a,l)=>a+out[l].K,0);
 console.log('line 1: deep share legs',late.join(','),pool(late,'bdH','bdN').toFixed(3),'/ legs',early.join(','),pool(early,'bdH','bdN').toFixed(3),'=',r.toFixed(3),r>1.1?'ACCUMULATES':r<0.9?'FALLS':'HOLDS',
  '| all share ratio',(pool(late,'bH','bN')/pool(early,'bH','bN')).toFixed(3),'| zQ/tick guard',(zt(late)/zt(early)).toFixed(3),'(>= 0.5)');}
