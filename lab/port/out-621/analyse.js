// world's own count on a mature restart: sum over universes of (n - boot) and of ticks since boot, at the final sample
const fs=require('fs'); for(const f of process.argv.slice(2)){ const L=fs.readFileSync(f,'utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(r=>r.slots);
  const z=L[L.length-1]; let nw=0, tk=0, al=0; for(const s of z.slots){ nw+=(s[3]|0)-(s[4]|0); tk+=(s[1]|0)-(s[5]|0); al+=s[2]|0; }
  console.log(f.split('/').pop(), 't', z.t, 'final', !!z.final, 'new', nw, 'ticks', tk, 'per tick', (nw/tk).toFixed(1), 'alive', al, 'U', z.slots.length, 'F', z.F); }
