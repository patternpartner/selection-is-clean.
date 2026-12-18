// #634: re-found fraction per window against the shadow's expected collision rate (the fraction of the 2^32 key space already set at the
// window's middle: distinct keys / 2^32). Excess = observed - expected is the true re-find rate (key-level).   node excess.js file...
for(const f of process.argv.slice(2)){ const L=require('fs').readFileSync(f,'utf8').trim().split('\n').filter(l=>l[0]==='{').map(JSON.parse); let prev=null; const rows=[];
  for(const r of L){ const d1=r.counted-r.refound, d0=prev?prev.counted-prev.refound:0, exp=((d0+d1)/2)/4294967296; rows.push(r.t+':'+(100*r.winFrac).toFixed(2)+'%/'+(100*exp).toFixed(2)+'%'); prev=r; }
  const z=L[L.length-1]; console.log(f.split('/').pop(),'n',z.n,'counted',z.counted,'rot',z.rotations,'| window observed/expected:',rows.join(' ')); }
