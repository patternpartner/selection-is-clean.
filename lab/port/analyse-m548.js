// #548 per run: distinct functions added (F last - first), ev.z255 and ev.zSum summed over universes at the last sample, universes
// under 1,000 alive at the last sample, ticks (summed slot ticks last - first), mean uncapped grade (zSum/zN). node analyse-m548.js a1 b1 ...
const fs=require('fs'),D=__dirname+'/'+(process.env.DIR||'out-m548')+'/';const R={};
for(const n of process.argv.slice(2)){if(!fs.existsSync(D+n+'.jsonl'))continue;
 const L=fs.readFileSync(D+n+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.F!==undefined&&r.slots);
 if(L.length<2)continue;const a=L[0],z=L[L.length-1];let z255=0,zs=0,zn=0,u=0,tk=0;const A={};for(const s of a.slots)if(s)A[s[0]]=s;
 for(const s of z.slots){if(!s)continue;const e=s[12]||{};z255+=e.z255||0;zs+=e.zSum||0;zn+=e.zN||0;if(s[2]<1000)u++;if(A[s[0]])tk+=s[1]-A[s[0]][1];}
 let mem=0;if(fs.existsSync(D+n+'.mem'))for(const l of fs.readFileSync(D+n+'.mem','utf8').split('\n')){const m=l.match(/total=(\d+)/);if(m)mem=Math.max(mem,+m[1]);}
 let gFull=0;for(const s of z.slots){if(s&&s[12])gFull+=s[12].gFull||0;}
 R[n]={F:z.F-a.F,gFull,slotsEnd:z.slots.filter(s=>s&&s[1]).length,memPeakMB:mem,z255,zSum:zs,meanZ:zs/Math.max(1,zn),under:u,ticks:tk,host:(fs.existsSync(D+n+'.host')?fs.readFileSync(D+n+'.host','utf8').trim():'')};
 console.log(n,JSON.stringify(R[n]));}
const g=k=>Object.keys(R).filter(n=>n[0]==k),m=(k,f)=>{const v=g(k).map(n=>R[n][f]);return v.reduce((x,y)=>x+y,0)/Math.max(1,v.length)};
for(const k of ['b','c','d'])if(g('a').length&&g(k).length){console.log(k.toUpperCase()+'/A count',(m(k,'F')/m('a','F')).toFixed(3),'z255',(m(k,'z255')/m('a','z255')).toFixed(3),'zSum',(m(k,'zSum')/m('a','zSum')).toFixed(3),'meanZ',(m(k,'meanZ')/m('a','meanZ')).toFixed(3),'ticks',(m(k,'ticks')/m('a','ticks')).toFixed(3),'under A',g('a').reduce((s,n)=>s+R[n].under,0),k.toUpperCase(),g(k).reduce((s,n)=>s+R[n].under,0),'slotsEnd min',Math.min(...g(k).map(n=>R[n].slotsEnd)));}
if(g('b').length&&g('c').length)console.log('C/B count',(m('c','F')/m('b','F')).toFixed(3));
