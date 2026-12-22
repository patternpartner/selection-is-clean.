// applies #625e's PREREG rule (primary: late z255; guard: late count) as written (late window: from the sample at t >= 900 s to the final sample)
const fs=require('fs'),O=__dirname, ok=r=>fs.existsSync(O+'/'+r+'.done'), host=r=>fs.readFileSync(O+'/'+r+'.host','utf8');
function sums(x){ let n=0,z=0,t=0; const S={}; for(const s of x.slots){ n+=(s[3]|0)-(s[4]|0); t+=(s[1]|0)-(s[5]|0); S[s[0]]=s; } return {n,t,S}; }
function mat(r){ if(!ok(r))return null; const L=fs.readFileSync(O+'/'+r+'.jsonl','utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.slots);
  const z=L.find(x=>x.final), m=L.find(x=>x.t>=900); if(!z||!m)return null; const a=sums(m), b=sums(z); let zz=0;
  for(const k in b.S){ const s=b.S[k], p=a.S[k]; const boot=(p&&p[4]===s[4]); zz+=((s[12]&&s[12].z255)||0)-((boot&&p[12]&&p[12].z255)||0); }
  return {late:b.n-a.n, z255:zz, ticks:b.t-a.t, total:b.n}; }
function fr(r){ if(!ok(r))return null; const z=fs.readFileSync(O+'/'+r+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(x=>x.F!==undefined&&x.final)[0]; return z?{F:z.F}:null; }
const P=[['kA1','kR1'],['kA2','kR2'],['kA3','kR3']], Q=[['mA1','mR1'],['mA2','mR2']]; const cr=[],zr=[]; let done=true;
for(const [a,c] of P){ const A=mat(a),C=mat(c); if(!A||!C){done=false;console.log(a,c,'-');continue;} const same=host(a)===host(c);
  console.log(a,c,'late A',(A.late/1e6).toFixed(1)+'M','L',(C.late/1e6).toFixed(1)+'M','ratio',(C.late/A.late).toFixed(3),'z255',(C.z255/A.z255).toFixed(3),'late ticks',(C.ticks/A.ticks).toFixed(3),'total',(C.total/A.total).toFixed(3),'same host',same);
  if(same){cr.push(C.z255/A.z255);zr.push(C.late/A.late);}else done=false; }
let qa=0,qc=0; for(const [a,c] of Q){ const A=fr(a),C=fr(c); if(!A||!C){done=false;console.log(a,c,'-');continue;} console.log(a,c,'F',A.F,C.F,(C.F/A.F).toFixed(3),'same host',host(a)===host(c)); if(host(a)!==host(c))done=false; qa+=A.F;qc+=C.F; }
const gm=cr.length?Math.exp(cr.reduce((s,x)=>s+Math.log(x),0)/cr.length):0, mz=zr.length?zr.reduce((s,x)=>s+x,0)/zr.length:0;
const c1=cr.length===3&&cr.every(x=>x>1)&&gm>=1.15, c2=mz>=0.95, c3=qa>0&&qc/qa>=0.95;
console.log('geo mean late z255',gm.toFixed(3),'late count mean',mz.toFixed(3),'#long',qa?(qc/qa).toFixed(3):'-','rule',{c1,c2,c3},done?(c1&&c2&&c3?'SHIP':'DEFAULTS STAY'):'(not complete)');
