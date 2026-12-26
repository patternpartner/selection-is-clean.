// #724: the circuits' table of a save, whatever its age, as arrays of instructions. hx 2: each a set of differences from the one before; hx 1: hex; none: base64 of 16-bit numbers.
// require('.../lab/port/ask-unpack.js')(P.world.ask) -> [Uint16Array]
const un=s=>{ const a=new Uint16Array(s.length>>2); for(let q=0;q<a.length;q++)a[q]=parseInt(s.slice(q*4,q*4+4),16); return a; };
module.exports=A=>{ const d=[]; for(const t of A.t){ if(A.hx!==1&&A.hx!==2){ const b=Buffer.from(t,'base64'), a=new Uint8Array(b.length); a.set(b); d.push(new Uint16Array(a.buffer)); continue; } if(t[0]!=='='){ d.push(un(t)); continue; }
  const r=d[d.length-1], a=[]; let j=0; for(const k of t.slice(1).match(/[CSH][0-9a-z]+/g)||[]){ const x=k.slice(1); if(k[0]==='H')for(const v of un(x))a.push(v); else { const n=parseInt(x,36); if(k[0]==='C')for(let q=0;q<n;q++)a.push(r[j+q]); j+=n; } } d.push(Uint16Array.from(a)); } return d; };
