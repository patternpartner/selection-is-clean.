// #633: per universe, T at the last sample before the reload, the ticks a universe runs in one sample interval, its boot T after it,
// and the rollback (T before + one interval of ticks, the time to the reload) - boot T.   node analyse.js rA.jsonl
const L=require('fs').readFileSync(process.argv[2],'utf8').trim().split('\n').map(JSON.parse);
const ri=L.findIndex(r=>r.reloaded); const pre=L.slice(0,ri).filter(r=>r.slots), post=L.slice(ri).filter(r=>r.slots);
const b=pre[pre.length-1], b0=pre[pre.length-2], a=post[0]; const out=[];
const by=(r,k)=>r.slots.find(x=>x&&x[0]===k);
for(let i=0;i<b.slots.length;i++){ const s=b.slots[i]; if(!s)continue; const s0=by(b0,s[0]), p=by(a,s[0]); if(!s0)continue; if(!s||!p||!p[16])continue;
  const rate=s[1]-s0[1], est=s[1]+rate*((a.t-b.t)/(b.t-b0.t)-0) , bt=p[16].bt; out.push({i,saved:s[16].lt>0,Tpre:s[1],lt:s[16].lt,rate,bt,roll:Math.round(s[1]+rate-bt)}); }
console.log('universes',out.length,'reload between t',b.t,'and',a.t);
console.log('rollback (ticks):',out.map(o=>o.roll).join(','));
console.log('pre-reload lag tk-lt:',b.slots.map(s=>s&&s[16]?s[16].tk-s[16].lt:'-').join(','));
console.log('ticks a sample interval:',out.map(o=>o.rate).join(','));
const r=out.map(o=>o.roll).sort((x,y)=>x-y); console.log('median rollback',r[r.length>>1],'max',r[r.length-1], 'median in intervals',(out.map(o=>o.roll/o.rate).sort((x,y)=>x-y))[out.length>>1].toFixed(2));
for(const k of [true,false]){ const o=out.filter(x=>x.saved===k); if(o.length) console.log(k?'had saved this boot':'had NOT saved this boot',o.length,'rollback',o.map(x=>x.roll).join(','),'in intervals',o.map(x=>(x.roll/x.rate).toFixed(1)).join(',')); }
