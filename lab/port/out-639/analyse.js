// #639: per arm, S, ticks K, inputs held, z255 and output fates (summed slot ev) at the last sample, and S by minute.
const fs=require('fs'), O=__dirname, R={};
for(const r of process.argv.slice(2).length?process.argv.slice(2):['da','db']){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f))continue;
  const L=fs.readFileSync(f,'utf8').trim().split('\n').map(s=>{try{return JSON.parse(s)}catch(e){return null}}).filter(x=>x&&x.S!==undefined); const z=L[L.length-1]; if(!z)continue;
  const ev={}; for(const s of z.slots||[]){ const e=s&&s[12]; if(e)for(const k of ['outs','paid','refused','trivial','dirty','z255','est','gReads','reads'])ev[k]=(ev[k]||0)+(e[k]||0); }
  R[r]={S:z.S,K:z.K,n:JSON.stringify(z.OPEN&&z.OPEN.n),z255:ev.z255,dirty:+(ev.dirty/ev.outs).toFixed(3),paid:+(ev.paid/ev.outs).toFixed(3),ref:+(ev.refused/ev.outs).toFixed(3),triv:+(ev.trivial/ev.outs).toFixed(3),
    perMin:L.map(x=>(x.S/1e6).toFixed(1)).join(' ')}; console.log(r,JSON.stringify(R[r])); }
if(R.da&&R.db)console.log('B/A S',(R.db.S/R.da.S).toFixed(3),'ticks',(R.db.K/R.da.K).toFixed(3),'z255',(R.db.z255/Math.max(1,R.da.z255)).toFixed(3));
