// #577: per leg of each arm: S (new to each universe this leg), ticks within the leg, S per tick, S over the leg's last 10 minutes,
// alive, inputs held, shuffle on (B). Then B/A per leg index and the registered reading on leg 3.
const fs=require('fs'), O=__dirname, R={};
const rd=f=>fs.readFileSync(f,'utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.S!==undefined);
for(const X of ['A1','B1','B2','A2','A3','B3']){ const f=O+'/'+X+'.jsonl'; if(!fs.existsSync(O+'/'+X+'.done')||!fs.existsSync(f))continue;
  const L=rd(f); if(L.length<2)continue; const a=L[0], z=L[L.length-1], at=t=>{let b=null;for(const x of L)if(x.t<=t)b=x;return b;};
  const m=at(z.t-600), K=(z.K-a.K)*(L.length)/(L.length-1);
  const on=X[0]==='B'?Object.values(z.arms||{}).reduce((s,v)=>s+(v.U|0),0):0;
  const g=[];for(let k=1;k<L.length;k++)g.push(((L[k].S-L[k-1].S)/1e6).toFixed(1));
  R[X]={S:z.S,K,late:z.S-m.S,lateK:z.K-m.K,A:z.A};
  console.log(X,'t',z.t,'S',(z.S/1e6).toFixed(1)+'M','ticks',Math.round(K),'perTick',Math.round(z.S/K),'late10',(R[X].late/1e6).toFixed(1)+'M','alive',z.A,'open',JSON.stringify(z.OPEN&&z.OPEN.n),X[0]==='B'?'shuffleOn '+on:'');
  console.log('   S a minute (M):',g.join(' ')); }
for(const i of [1,2,3]){ const a=R['A'+i], b=R['B'+i]; if(!a||!b)continue; const q=b.S/a.S;
  console.log('leg',i,'B/A',q.toFixed(3),'per tick',(q/(b.K/a.K)).toFixed(3),'late10 B/A',(b.late/a.late).toFixed(3),
    i===3?'-> '+(q<=0.5?'SELECTED at this horizon':q>=0.8?'NOT selected at this horizon':'cannot say'):''); }
