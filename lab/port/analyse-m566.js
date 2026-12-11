// #566: per chain run, summed over its 4 legs (engine counters restart at every reload, so each leg is its last sample minus its first):
// F added (union, last of leg 4 minus first of leg 1, the union carries across legs), ev.est / estD / swaps / swapRegs / swapGround added,
// z255 added, universes under 1,000 and universes reporting at the last sample of leg 4, ticks run.   node analyse-m566.js a1 b1 b2 a2
const fs=require('fs'),D=__dirname+'/'+(process.env.DIR||'out-m566')+'/';const R={};
for(const n of process.argv.slice(2)){if(!fs.existsSync(D+n+'.jsonl'))continue;
 const rows=fs.readFileSync(D+n+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.F!==undefined&&r.slots);
 const by={};for(const r of rows)(by[r.leg]=by[r.leg]||[]).push(r);const legs=Object.keys(by).map(Number).sort((a,b)=>a-b);if(!legs.length)continue;
 const o={legs:legs.length,est:0,estD:0,swaps:0,swapRegs:0,swapGround:0,z255:0,ticks:0,swapU:0};const swU={};
 for(const g of legs){const v=by[g],a=v[0],z=v[v.length-1];const A={};for(const s of a.slots)if(s)A[s[0]]=s;
  for(const s of z.slots){if(!s)continue;const e=s[12]||{},p=(A[s[0]]||[])[12]||{};for(const k of ['est','estD','swaps','swapRegs','swapGround','z255'])o[k]+=(e[k]||0)-(p[k]||0);
   if((e.swaps||0)>0)swU[s[0]]=1;if(A[s[0]])o.ticks+=s[1]-A[s[0]][1];}}
 const f=by[legs[0]][0],z=by[legs[legs.length-1]].slice(-1)[0];o.F=z.F-f.F;o.swapU=Object.keys(swU).length;o.reporting=z.slots.filter(s=>s&&s[1]).length;o.under=z.slots.filter(s=>s&&s[2]<1000).length;
 R[n]=o;console.log(n,JSON.stringify(o));}
const g=k=>Object.keys(R).filter(n=>n[0]==k),m=(k,f)=>{const v=g(k).map(n=>R[n][f]);return v.reduce((x,y)=>x+y,0)/Math.max(1,v.length)};
if(g('a').length&&g('b').length)console.log('B/A F',(m('b','F')/m('a','F')).toFixed(3),'z255',(m('b','z255')/m('a','z255')).toFixed(3),'est A',m('a','est').toFixed(0),'B',m('b','est').toFixed(0),'ticks',(m('b','ticks')/m('a','ticks')).toFixed(3),'under A',g('a').reduce((s,n)=>s+R[n].under,0),'B',g('b').reduce((s,n)=>s+R[n].under,0),'swapU min B',Math.min(...g('b').map(n=>R[n].swapU)));
