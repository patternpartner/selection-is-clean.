// #582: per leg of a field night (out-long/NAME.jsonl, last full sample of each leg): S, zLo, zQ, zN, mean uncapped grade zSum/zN,
// establishment, inputs held. ev counters are since each leg's boot.   node lab/port/z-fieldnight.js fn3
const fs=require('fs'),N=process.argv[2]||'fn3',L=fs.readFileSync(__dirname+'/out-long/'+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.slots&&r.leg);
const by={}; for(const r of L)by[r.leg]=r; const u32=x=>{x=+x||0;return x<0?x+4294967296:x};
for(const l of Object.keys(by).map(Number).sort((a,b)=>a-b)){const f=by[l],e=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0),S=f.slots.reduce((a,s)=>a+u32(s[3])-u32(s[4]),0);
 const inp={};for(const s of f.slots)inp[s[10]]=(inp[s[10]]||0)+1;
 console.log('leg',l,'S',(S/1e6).toFixed(1)+'M','zLo',(e('zLo')/1e6).toFixed(2)+'M','zQ',(e('zQ')/1e6).toFixed(3)+'M','zN',e('zN'),'grade',(e('zSum')/Math.max(1,e('zN'))).toFixed(0),'est',e('est')+'/'+e('estD'),'inputs',JSON.stringify(inp)); }
