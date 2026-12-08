// #557: per leg, established functions per 1,000 ticks (seen().ev.est, slot [12], cumulative since a universe's boot, so read within a
// leg), summed over universes (#557 amendment: WHOLE=1 reads the whole leg), from each universe's first sample at least 1,000 of its own ticks into the leg (a reload cuts
// establishment, which needs a later window) to its last sample; a universe that re-booted in the leg is skipped. Beside it: the
// uncapped mean grade of what was paid new (zSum/zN) and the share above 255, the age split (estA1/2/4), universes under 1,000.
//   node lab/port/analyse-est.js ln9
const fs=require('fs'),N=process.argv[2]||'ln9',R=fs.readFileSync(__dirname+'/out-long/'+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots);
const legs={};for(const r of R)(legs[r.leg]=legs[r.leg]||[]).push(r);const rows={};
for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const rs=legs[l],a0=rs[0],z=rs[rs.length-1];const A0={};for(const s of a0.slots)A0[s[0]]=s;
 let est=0,tk=0,a1=0,a2=0,a4=0,zS=0,zN=0,z255=0,u=0;
 for(const s of z.slots){const p0=A0[s[0]];if(!p0||!s[12]||!p0[12]||s[4]!==p0[4])continue;
  let b=p0; if(!process.env.WHOLE){ const base=rs.find(r=>{const q=r.slots.find(x=>x[0]===s[0]);return q&&q[4]===s[4]&&q[1]-p0[1]>=1000;});if(!base)continue;b=base.slots.find(x=>x[0]===s[0]);
  if(s[1]-b[1]<1000)continue; }u++;est+=s[12].est-b[12].est;a1+=s[12].estA1-b[12].estA1;a2+=s[12].estA2-b[12].estA2;a4+=s[12].estA4-b[12].estA4;tk+=s[1]-b[1];
  zS+=(s[12].zSum||0)-(p0[12].zSum||0);zN+=(s[12].zN||0)-(p0[12].zN||0);z255+=(s[12].z255||0)-(p0[12].z255||0);}
 rows[l]={est,tk,r:1000*est/Math.max(1,tk)};
 console.log('leg',l,'t',z.t,'univ',u,'est',est,'per1000ticks',(1000*est/Math.max(1,tk)).toFixed(2),'age 1/2-3/4+',a1,a2,a4,'| uncapped grade',(zS/Math.max(1,zN)).toFixed(1),'>255',(z255/Math.max(1,zN)).toFixed(3),
  '| at12',(z.OPEN&&z.OPEN.n&&z.OPEN.n['12'])||0,'under1000',z.slots.filter(s=>s[2]<1000).length);}
const avg=ls=>{let e=0,t=0;for(const l of ls)if(rows[l]){e+=rows[l].est;t+=rows[l].tk;}return t?1000*e/t:NaN;};
console.log('legs 2-3',avg([2,3]).toFixed(2),'legs 6-8',avg([6,7,8]).toFixed(2),'legs 20-22',avg([20,21,22]).toFixed(2));
