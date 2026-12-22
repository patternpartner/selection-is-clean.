// #637: S over the last 10 minutes (S at t=1200 minus S at t=600) for A and B, B/A against the registered reading; per-minute S gains beside.
const fs=require('fs'), O=__dirname, R={};
for(const r of ['A','B']){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f))continue; const L=fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse).filter(x=>x.S!==undefined);
  const at=t=>{ let b=null; for(const x of L) if(x.t<=t)b=x; return b; }; const a=at(600), z=at(1200); if(!a||!z)continue;
  const g=[]; for(let k=1;k<L.length;k++) g.push(Math.round((L[k].S-L[k-1].S)/1e6));
  R[r]={late:z.S-a.S, ticksLate:z.K-a.K, arms:JSON.stringify(z.arms||null)}; console.log(r,'S late',R[r].late,'ticks late',R[r].ticksLate,'arms',R[r].arms,'| S gain a minute (M):',g.join(' ')); }
if(R.A&&R.B){ const q=R.B.late/R.A.late; console.log('B/A',q.toFixed(3),'per tick',(q/(R.B.ticksLate/R.A.ticksLate)).toFixed(3),'->',q>=0.8?'NOT selection-driven at this horizon':q<=0.5?'selection still drives it':'one pair cannot say'); }
