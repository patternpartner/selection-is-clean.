// #555: per leg (its last sample), universes under 1,000 alive, universes with any moved law, universes with birth cost away from 0.25,
// trials running, the output mix (paid/copy/trivial share of outputs within the leg) and the depletion run lengths (legs in a row
// ending under 1,000) for the registered reading.   node lab/port/analyse-law.js ln7
const fs=require('fs'),N=process.argv[2]||'ln7',R=fs.readFileSync(__dirname+'/out-long/'+N+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(r=>r.F!==undefined);
const legs={};for(const r of R)(legs[r.leg]=legs[r.leg]||[]).push(r);const run={};let maxRun=0,maxU='';
for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const a=legs[l][0],z=legs[l][legs[l].length-1];const A={};for(const s of a.slots)A[s[0]]=s;
 const t={outs:0,paid:0,refused:0,trivial:0};for(const s of z.slots){const p=A[s[0]];if(!p||s[4]!==p[4]||!s[12]||!p[12])continue;for(const k in t)t[k]+=s[12][k]-p[12][k];}
 const dep=z.slots.filter(s=>s[2]<1000).map(s=>s[0]);for(const s of z.slots){run[s[0]]=s[2]<1000?(run[s[0]]||0)+1:0;if(run[s[0]]>maxRun){maxRun=run[s[0]];maxU=s[0];}}
 const law=z.slots.map(s=>s[14]).filter(Boolean),moved=law.filter(x=>x.moved&&Object.keys(x.moved).length).length,bec=law.filter(x=>Math.abs(x.bec-0.25)>1e-9).map(x=>x.bec),tri=law.filter(x=>x.trial).length;
 console.log('leg',l,'t',z.t,'under1000',dep.length,dep.join(','),'| moved',moved,'bec!=0.25',bec.length,bec.length?'['+bec.map(b=>b.toFixed(3)).join(',')+']':'','trials',tri,
  '| paid',(t.paid/Math.max(1,t.outs)).toFixed(2),'copy',(t.refused/Math.max(1,t.outs)).toFixed(2),'trivial',(t.trivial/Math.max(1,t.outs)).toFixed(2));}
console.log('longest run of legs ending under 1,000:',maxRun,maxU);
