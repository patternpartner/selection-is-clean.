// applies #628's PREREG rule as written: fresh pairs on whole-run F (primary), D.ge17 (co-primary), inputs held (guard); #long guard
const fs=require('fs'),O=__dirname, ok=r=>fs.existsSync(O+'/'+r+'.done'), host=r=>fs.readFileSync(O+'/'+r+'.host','utf8');
function fin(r){ if(!ok(r))return null; const L=fs.readFileSync(O+'/'+r+'.jsonl','utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.F!==undefined);
  const z=L.find(x=>x.final)||null; if(!z)return null; let inp=0; for(const k in (z.OPEN&&z.OPEN.n)||{})inp+=(+k)*z.OPEN.n[k]; return {F:z.F, g17:(z.D&&z.D.ge17)||0, inp, t:z.t}; }
const P=[['fA1','fK1'],['fA2','fK2'],['fA3','fK3']], Q=[['lA1','lK1'],['lA2','lK2']]; const cr=[],dr=[]; let ia=0,ik=0,done=true;
for(const [a,k] of P){ const A=fin(a),K=fin(k); if(!A||!K){done=false;console.log(a,k,'-');continue;} const same=host(a)===host(k); if(!same)done=false;
  console.log(a,k,'F',A.F,K.F,(K.F/A.F).toFixed(3),'ge17',(K.g17/A.g17).toFixed(3),'inputs',A.inp,K.inp,'same host',same); cr.push(K.F/A.F); dr.push(K.g17/A.g17); ia+=A.inp; ik+=K.inp; }
let qa=0,qk=0; for(const [a,k] of Q){ const A=fin(a),K=fin(k); if(!A||!K){done=false;console.log(a,k,'-');continue;} if(host(a)!==host(k))done=false; console.log(a,k,'F',A.F,K.F,(K.F/A.F).toFixed(3),'same host',host(a)===host(k)); qa+=A.F; qk+=K.F; }
const geo=v=>v.length?Math.exp(v.reduce((s,x)=>s+Math.log(x),0)/v.length):0;
const c1=cr.length===3&&cr.every(x=>x>1)&&geo(cr)>=1.10, c2=dr.length===3&&dr.every(x=>x>=0.95)&&geo(dr)>=1.00, c3=qa>0&&qk/qa>=0.95, c4=ia>0&&ik>=0.97*ia;
console.log('geo F',geo(cr).toFixed(3),'geo ge17',geo(dr).toFixed(3),'#long',qa?(qk/qa).toFixed(3):'-','inputs K/A',ia?(ik/ia).toFixed(3):'-','rule',{c1,c2,c3,c4},done?(c1&&c2&&c3&&c4?'SHIP':'DEFAULTS STAY'):'(not complete)');
