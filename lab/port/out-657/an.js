// #656: per window (1,000 ticks) new functions, structured (zLo, sampled), structured share, from the EVERY lines
const fs=require('fs');
for(const f of fs.readdirSync('.').filter(f=>f.endsWith('.err')).sort()){ const L=fs.readFileSync(f,'utf8').split('\n').filter(l=>l.startsWith('{')).map(l=>JSON.parse(l));
  let p={seen:0,zLo:0,zN:0,zQ:0,ms:0}, out=[]; for(const r of L){ const ds=r.seen-p.seen, dz=r.zLo-p.zLo, dn=r.zN-p.zN; out.push(`t${r.t}[${((r.ms-(p.ms||0))/1000).toFixed(0)}s]:${(ds/1e6).toFixed(1)}M/${(dz/1e6).toFixed(1)}M(${(dz/Math.max(1,dn)).toFixed(2)})q${(((r.zQ||0)-(p.zQ||0))/1e6).toFixed(1)}`); p=r; }
  console.log(f.replace('.err',''), 'alive', L.length?L[L.length-1].alive:'-', 'zRef', L.length?L[L.length-1].zRef:'-', out.join(' ')); }
