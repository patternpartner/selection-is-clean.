// #636: per run, the final sample's S, ticks K, inputs held (OPEN.n), z255 and est summed over universes (slot ev, column 12), and the
// browser's memory peak and its rise over the last 10 minutes; then B/A per pair (a1-b1, b2-a2) against the registered rule.
const fs=require('fs'), O=__dirname; const R={};
for(const r of ['a1','b1','b2','a2']){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f))continue; const L=fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse);
  const z=L.filter(x=>x.S!==undefined).pop(); if(!z)continue; let z255=0, est=0; for(const s of z.slots||[]){ const ev=s&&s[12]; if(ev){ z255+=ev.z255|0; est+=ev.est|0; } }
  const M=fs.existsSync(O+'/'+r+'.mem')?fs.readFileSync(O+'/'+r+'.mem','utf8').trim().split('\n').map(l=>{ const m=l.match(/^(\d+) total=(\d+)/); return m?[+m[1],+m[2]]:null; }).filter(Boolean):[];
  const peak=Math.max(0,...M.map(x=>x[1])), tEnd=M.length?M[M.length-1][0]:0, at=t=>{ let b=null; for(const x of M) if(x[0]<=t)b=x; return b?b[1]:0; };
  const rise=at(tEnd-600)>0?at(tEnd)/at(tEnd-600)-1:null;
  R[r]={S:z.S,K:z.K,n:JSON.stringify(z.OPEN&&z.OPEN.n),z255,est,memPeak:peak,memRise10:rise===null?null:+rise.toFixed(3)}; console.log(r,JSON.stringify(R[r])); }
for(const [a,b] of [['a1','b1'],['a2','b2']]) if(R[a]&&R[b]) console.log('pair',a,b,'S',(R[b].S/R[a].S).toFixed(3),'ticks',(R[b].K/R[a].K).toFixed(3),'z255',(R[b].z255/Math.max(1,R[a].z255)).toFixed(3),
  'est',(R[b].est/Math.max(1,R[a].est)).toFixed(3),'| M',R[b].memPeak<=2800&&(R[b].memRise10===null||R[b].memRise10<0.10)?'pass':'FAIL','S',R[b].S>=0.9*R[a].S?'pass':'FAIL');
