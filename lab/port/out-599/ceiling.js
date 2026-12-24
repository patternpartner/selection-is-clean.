// #599 part 1: the skill ceiling on #590's night. Per universe per save: income per step = ze (the save's world.open.ze, pay per payment) x paid/steps (the leg's ev counters,
// last sample of the leg the save followed), against the ceiling 58 x 0.5 = 29.
const fs=require('fs'),D='/home/user/p591/',U=['collective','u0','u1'],legs=[2,5,8,11,14,17,20];
const L=fs.readFileSync(__dirname+'/../out-phone/p590.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots&&r.slots[0][12]);
const out={}; for(const g of legs){ const R=L.filter(r=>r.leg===g), b=R[R.length-1], n='n'+String(g).padStart(2,'0'); out[n]={};
  for(const u of U){ const ze=JSON.parse(JSON.parse(fs.readFileSync(D+n+'-'+u+'.json')).p).world.open.ze, s=b.slots.find(x=>x[0]===u||x[0].endsWith(u)), e=s[12], ps=e.paid/e.steps, ips=ze*ps;
    out[n][u]=ips; console.log(n,'leg',g,u.padEnd(10),'ze',ze.toFixed(2),'paid/steps',ps.toFixed(3),'income/step',ips.toFixed(2),'of 29 =',(ips/29).toFixed(3)); } }
for(const u of U){ const after=['n11','n14','n17','n20'].map(n=>out[n][u]), base=out.n08[u], mx=Math.max(...after); console.log(u.padEnd(10),'after save 3 (n08 '+base.toFixed(2)+'): max later',mx.toFixed(2),'rise',(mx/base).toFixed(3),mx/base>1.10?'RISES >10%':'holds'); }
