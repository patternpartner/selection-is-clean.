// #581 (asked by #650): per leg of a phone night, the uncapped grade of new functions (sum ev.zSum / sum ev.zN over universes, since each
// leg's boot; zSum is sampled 1 in TASK_ZSAMP) and its share of a random 8-input table's grade (234, #650's oSz of noise).
//   node lab/port/z-phonenight.js pn5
const fs=require('fs'),N=process.argv[2]||'pn5',L=fs.readFileSync(__dirname+'/out-phone/'+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.slots&&r.leg);
const by={}; for(const r of L)by[r.leg]=r;
console.log(Object.keys(by).map(Number).sort((a,b)=>a-b).map(l=>{const f=by[l],e=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0),z=e('zSum')/Math.max(1,e('zN'));
  const zl=e('zLo');return 'leg '+l+' zLo '+zl+' z '+z.toFixed(1)+' ('+(z/234).toFixed(2)+' of noise) est '+e('est')+'/'+e('estD');}).join('\n'));
