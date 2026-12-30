;{ const _s=askSave; askSave=function(){ /* #764 check: for each key in KEYSET (JSON array), how many of THIS save's living put it out (any block of their circuit).  KEYSET=f DUMP=out PATCH=this ... */
  const fs=require_('fs'), K=new Set(JSON.parse(fs.readFileSync(process_.env.KEYSET))), cnt=new Map(); let n=0; const bh=new Map();
  for(let i=0;i<N;i++){ if(!palive[i]||aProg[i]===null)continue; n++; const p=aProg[i], B=p.b!==undefined?p.b:askChunk(p), s=new Set(); for(const z of B){ let h=bh.get(z); if(!h){ h=[]; for(let q=0;q<z.a.length;q++){ const y=(z.a[q]>>>0)*2097152+z.b[q]; if(K.has(y))h.push(y); } bh.set(z,h); } for(const y of h)s.add(y); } for(const y of s)cnt.set(y,(cnt.get(y)||0)+1); }
  const b=[0,0,0,0]; for(const y of K){ const c=cnt.get(y)||0; b[c===0?0:c<4?1:c<0.025*n?2:3]++; }
  fs.writeFileSync(process_.env.DUMP,JSON.stringify({alive:n,keys:K.size,none:b[0],one_to_3:b[1],under_2_5pct:b[2],at_least_2_5pct:b[3]})); return _s(); }; }
