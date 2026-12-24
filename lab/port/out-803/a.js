// #803(a): what creatures hold ("a creature does") at generations 12/14 (-> 13) and 20, per SDN x TRUNC cell, seeds 51-56. Target: about 1.2 at 13 and 1.7 at 20 (the engine's F3).
const fs=require('fs'),S=[51,52,53,54,55,56],m=a=>a.reduce((s,x)=>s+x,0)/a.length;
const rows=[]; for(const sd of ['.15','.4','.8','1.5'])for(const tr of ['.1','.3','.6']){ const v=S.map(s=>{ const L=fs.readFileSync(`${__dirname}/a-sdn${sd}-tr${tr}-s${s}.txt`,'utf8').trim().split('\n'), g=l=>+l.match(/a creature does ([\d.]+)/)[1]; return [g(L[5]),g(L[6]),g(L[9])]; });
  const d13=m(v.map(x=>(x[0]+x[1])/2)),d20=m(v.map(x=>x[2])), err=Math.abs(Math.log(d13/1.2))+Math.abs(Math.log(d20/1.7));
  rows.push([sd,tr,m(v.map(x=>x[0])),m(v.map(x=>x[1])),d13,d20,Math.min(...v.map(x=>x[2])),Math.max(...v.map(x=>x[2])),err]); }
console.log('SDN  TRUNC | gen12  gen14  ~13 | gen20 (min-max) | distance from 1.2/1.7');
for(const r of rows) console.log(`${r[0].padEnd(4)} ${r[1].padEnd(4)}  | ${r[2].toFixed(2)}  ${r[3].toFixed(2)}  ${r[4].toFixed(2)} | ${r[5].toFixed(2)} (${r[6].toFixed(1)}-${r[7].toFixed(1)}) | ${r[8].toFixed(3)}`);
rows.sort((a,b)=>a[8]-b[8]); console.log('closest:',rows.slice(0,3).map(r=>`SDN ${r[0]} TRUNC ${r[1]} (${r[4].toFixed(2)}, ${r[5].toFixed(2)})`).join('; '));
