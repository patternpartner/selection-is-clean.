// #580: establishment per leg of a night (ev.est / ev.estD summed over universes at each leg's last sample; counted since that leg's boot).
//   node lab/port/est-fieldnight.js fn2 [fn1]
const fs=require('fs'),D=__dirname+'/out-long/';
for(const N of process.argv.slice(2)){ const L=fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.slots&&r.leg);
 const by={}; for(const r of L)by[r.leg]=r; console.log(N, Object.keys(by).map(Number).sort((a,b)=>a-b).map(l=>{const f=by[l],e=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0);return l+':'+e('est')+'/'+e('estD');}).join(' ')); }
