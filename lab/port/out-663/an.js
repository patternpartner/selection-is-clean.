const fs=require('fs'); const ZN=[0,0,0,0,0,26,56,114,234,473,951,1901,3809];
const rows=f=>fs.readFileSync(f,'utf8').split('\n').filter(l=>l.startsWith('{')).map(JSON.parse);
for(const s of [11,12,13]){ const o={}; for(const a of ['base','z4k']){ const R=rows(a+'-s'+s+'.rows'), J=JSON.parse(fs.readFileSync(a+'-s'+s+'.json','utf8')); const L=R[R.length-1], M=R[2];
  o[a]={seen:L.seen, zQ:L.zQ, zLo:L.zLo, s:L.ms/1000, n:L.n, late:{seen:L.seen-M.seen, zQ:L.zQ-M.zQ, s:(L.ms-M.ms)/1000}, z:J.ev&&J.ev.zN?(J.ev.zSum/J.ev.zN):null, ze:L.ze}; }
  const b=o.base,z=o.z4k;
  console.log('seed',s,'| n',b.n,z.n,'| count',z.seen/b.seen|0?(z.seen/b.seen).toFixed(2):(z.seen/b.seen).toFixed(2),'| zQ',(z.zQ/b.zQ).toFixed(2),'| zQ/cpu',((z.zQ/z.s)/(b.zQ/b.s)).toFixed(2),'| late zQ/cpu',((z.late.zQ/z.late.s)/(b.late.zQ/b.late.s)).toFixed(2),'| count/cpu',((z.seen/z.s)/(b.seen/b.s)).toFixed(2),'| wall',b.s.toFixed(0),z.s.toFixed(0)); }
