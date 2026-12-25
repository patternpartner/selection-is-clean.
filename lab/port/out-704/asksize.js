// #704 SIZE line: the ask part of each universe's snapshot (world.ask), gzipped, as a share of the gzipped snapshot (the population record the worker stores).
//   node lab/port/out-704/asksize.js prefix-<slot>.json ...
const fs=require('fs'), zlib=require('zlib'), path=require('path');
for(const f of process.argv.slice(2)){ const r=JSON.parse(fs.readFileSync(f,'utf8')); const p=typeof r.p==='string'?r.p:JSON.stringify(r.p); const P=JSON.parse(p);
  const a=P.world&&P.world.ask!==undefined?JSON.stringify(P.world.ask):''; const zs=zlib.gzipSync(p).length, za=a?zlib.gzipSync(a).length:0;
  console.log(path.basename(f).padEnd(28),'snapshot',p.length,'gz',zs,'| world.ask',a.length,'gz',za,'| share of gz',(100*za/zs).toFixed(2)+'%'); }
