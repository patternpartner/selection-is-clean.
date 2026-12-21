// #639 decision set: applies PREREG.md's rule. Window = the 600 s sample to the last (mature, phone); fresh = last sample.
const fs=require('fs'), O=__dirname;
const rd=r=>{ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f))return null; const L=fs.readFileSync(f,'utf8').trim().split('\n').map(s=>{try{return JSON.parse(s)}catch(e){return null}}).filter(x=>x&&x.S!==undefined); return L.length?L:null; };
const z=x=>(x.slots||[]).reduce((s,r)=>s+(((r||[])[12]||{}).z255|0),0);
const win=r=>{ const L=rd(r); if(!L)return null; const a=L.find(x=>x.t>=600)||L[0], b=L[L.length-1]; return {S:b.S-a.S,z:z(b)-z(a),K:b.K-a.K,t:[a.t,b.t],Mpk:Math.max(...L.map(x=>x.M||0)),U:b.U,A:b.A}; };
const geo=a=>Math.exp(a.reduce((s,x)=>s+Math.log(x),0)/a.length);
const P=[['m-a1','m-b1'],['m-a2','m-b2'],['m-a3','m-b3']], rs=[], rz=[];
for(const [a,b] of P){ const A=win(a), B=win(b); if(!A||!B){ console.log(a,b,'not both run'); continue; } rs.push(B.S/A.S); rz.push(B.z/Math.max(1,A.z));
  console.log(a,JSON.stringify(A)); console.log(b,JSON.stringify(B)); console.log(' pair S',(B.S/A.S).toFixed(3),'z255',(B.z/Math.max(1,A.z)).toFixed(3),'ticks',(B.K/A.K).toFixed(3)); }
let s1=null; if(rs.length===3){ const g=geo(rs), gz=geo(rz), up=rs.filter(x=>x>1).length; s1=g>=1.10&&up>=2&&gz>=0.90?'PASS':(g<1.0?'FAIL':'INCONCLUSIVE'); console.log('set 1: S geo',g.toFixed(3),'pairs>1',up,'z255 geo',gz.toFixed(3),'->',s1); }
const pa=win('p-a'), pb=win('p-b'); let s2=null; if(pa&&pb){ s2=(pb.S/pa.S>=0.95&&pb.Mpk<=1.10*pa.Mpk)?'PASS':'FAIL'; console.log('p-a',JSON.stringify(pa)); console.log('p-b',JSON.stringify(pb)); console.log('set 2: S',(pb.S/pa.S).toFixed(3),'mem',(pb.Mpk/pa.Mpk).toFixed(3),'->',s2); }
const last=r=>{ const L=rd(r); return L?L[L.length-1]:null; }; let s3=null; const f=[['f-a1','f-b1'],['f-a2','f-b2']].map(([a,b])=>{ const A=last(a),B=last(b); return A&&B?{r:B.S/A.S,t:[A.t,B.t],K:B.K/A.K}:null; });
if(f[0]&&f[1]){ s3=f.every(x=>x.r>=1.2)?'PASS':'FAIL'; console.log('set 3:',JSON.stringify(f),'->',s3); }
if(s1&&s2&&s3) console.log('VERDICT', s1==='PASS'&&s2==='PASS'&&s3==='PASS'?'SHIP':(s1==='FAIL'||s2==='FAIL'?'NOT SHIP':'INCONCLUSIVE'));
