// applies #623 PREREG's rule as written (within-host pairs)
const fs=require('fs'),O=__dirname, ok=r=>fs.existsSync(O+'/'+r+'.done'), host=r=>fs.readFileSync(O+'/'+r+'.host','utf8');
function mat(r){ if(!ok(r))return null; const L=fs.readFileSync(O+'/'+r+'.jsonl','utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.slots);
  const z=L.find(x=>x.final),a=L[0]; if(!z)return null; const A={}; for(const s of a.slots)A[s[0]]=s; let nw=0,z255=0,tk=0;
  for(const s of z.slots){ nw+=(s[3]|0)-(s[4]|0); tk+=(s[1]|0)-(s[5]|0); z255+=((s[12]&&s[12].z255)||0)-((A[s[0]]&&A[s[0]][12]&&A[s[0]][12].z255)||0); } return {nw,z255,tk}; }
function fr(r){ if(!ok(r))return null; const z=fs.readFileSync(O+'/'+r+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(x=>x.F!==undefined&&x.final)[0]; return z?{F:z.F}:null; }
const P=[['pA1','pL1'],['pA2','pL2'],['pA3','pL3']], Q=[['qA1','qL1'],['qA2','qL2']]; const cr=[],zr=[]; let done=true;
for(const [a,c] of P){ const A=mat(a),C=mat(c); if(!A||!C){done=false;console.log(a,c,'-');continue;} const same=host(a)===host(c);
  console.log(a,c,'A',(A.nw/1e6).toFixed(1)+'M','C',(C.nw/1e6).toFixed(1)+'M','ratio',(C.nw/A.nw).toFixed(3),'z255',(C.z255/A.z255).toFixed(3),'per tick',((C.nw/C.tk)/(A.nw/A.tk)).toFixed(3),'same host',same);
  if(same){cr.push(C.nw/A.nw);zr.push(C.z255/A.z255);}else done=false; }
let qa=0,qc=0; for(const [a,c] of Q){ const A=fr(a),C=fr(c); if(!A||!C){done=false;console.log(a,c,'-');continue;} console.log(a,c,'F',A.F,C.F,(C.F/A.F).toFixed(3),'same host',host(a)===host(c)); if(host(a)!==host(c))done=false; qa+=A.F;qc+=C.F; }
const gm=cr.length?Math.exp(cr.reduce((s,x)=>s+Math.log(x),0)/cr.length):0, mz=zr.length?zr.reduce((s,x)=>s+x,0)/zr.length:0;
const c1=cr.length===3&&cr.every(x=>x>1)&&gm>=1.10, c2=mz>=0.90, c3=qa>0&&qc/qa>=0.95;
console.log('geo mean',gm.toFixed(3),'z255 mean',mz.toFixed(3),'#long',qa?(qc/qa).toFixed(3):'-','rule',{c1,c2,c3},done?(c1&&c2&&c3?'SHIP':'DEFAULTS STAY'):'(not complete)');
