// #578: per leg, S = sum over universes of n - boot at the final full read; ticks within the leg from the per-minute K (x n/(n-1));
// paid outputs per VM step (sum ev.paid / sum ev.steps); restored; memory peak. Then B/A per leg index and the registered reading on leg 3.
const fs=require('fs'),D=__dirname+'/',R={};
for(const X of ['A1','B1','B2','A2','A3','B3']){ if(!fs.existsSync(D+X+'.done')||!fs.existsSync(D+X+'.jsonl'))continue;
 const L=fs.readFileSync(D+X+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}); const fin=L.filter(r=>r.slots).pop();
 if(!fin){console.log(X,'NO FINAL READ');continue;} const K=L.filter(r=>r.K!==undefined&&!r.slots).map(r=>r.K);
 const sum=f=>fin.slots.reduce((a,s)=>a+f(s),0), ev=k=>sum(s=>((s[12]||{})[k]||0));
 const S=sum(s=>(s[3]|0)-(s[4]|0)), tk=K.length>1?Math.round((K[K.length-1]-K[0])*K.length/(K.length-1)):null;
 let mem=0; if(fs.existsSync(D+X+'.mem'))for(const l of fs.readFileSync(D+X+'.mem','utf8').split('\n')){const m=l.match(/total=(\d+)/);if(m)mem=Math.max(mem,+m[1]);}
 R[X]={S,ticks:tk,perTick:tk?Math.round(S/tk):null,paidPerStep:+(ev('paid')/Math.max(1,ev('steps'))).toFixed(4),outsPerStep:+(ev('outs')/Math.max(1,ev('steps'))).toFixed(4),
   full:ev('full'),restored:fin.slots.map(s=>s[6]).join('/'),alive:fin.slots.map(s=>s[2]).join('/'),inputs:fin.slots.map(s=>s[10]).join('/'),mem};
 console.log(X,JSON.stringify(R[X])); }
for(const i of [1,2,3]){ const a=R['A'+i],b=R['B'+i]; if(!a||!b)continue; const q=b.S/a.S;
 console.log('leg',i,'B/A',q.toFixed(3),'per tick',(b.perTick/a.perTick).toFixed(3),'ticks',(b.ticks/a.ticks).toFixed(3),'paid/step',(b.paidPerStep/a.paidPerStep).toFixed(3),
  i===3?'-> '+(q>=1?'PHONE PASSES':q<=0.95?'PHONE FAILS':'INCONCLUSIVE'):''); }
