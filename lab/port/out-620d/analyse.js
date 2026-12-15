// #620 decision set: applies PREREG.md's rule as written. node lab/port/out-620d/analyse.js
const fs=require('fs'), O=__dirname;
function fin(r){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f))return null; const L=fs.readFileSync(f,'utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.F!==undefined);
  const z=L.find(x=>x.t===1200&&x.final)||null; if(!z)return null; const n=z.OPEN&&z.OPEN.n||{}; let ge7=0; for(const k in n) if(+k>=7)ge7+=n[k];
  return {F:z.F, deep:L.reduce((a,x)=>a+(x.D&&x.D.ge17||0),0), ge7, K:z.K, host:fs.existsSync(O+'/'+r+'.host')?fs.readFileSync(O+'/'+r+'.host','utf8').split('\n')[0].replace(/.*:\s*/,''):'?'}; }
const R={}; for(const r of ['A1','B1','B2','A2','B3','A3','A4','B4','LA1','LB1','LB2','LA2']){ R[r]=fin(r); console.log(r, R[r]?JSON.stringify(R[r]):'-'); }
const med=a=>{ const s=a.slice().sort((x,y)=>x-y), m=s.length>>1; return s.length%2?s[m]:(s[m-1]+s[m])/2; };
const pr=[1,2,3,4].filter(k=>R['A'+k]&&R['B'+k]); if(pr.length<4){ console.log('incomplete:', pr.length,'of 4 pairs'); }
const rF=pr.map(k=>R['B'+k].F/R['A'+k].F), rD=pr.map(k=>R['B'+k].deep/R['A'+k].deep);
const As=pr.map(k=>R['A'+k].F), Bs=pr.map(k=>R['B'+k].F);
const c1=Math.min(...Bs)>Math.max(...As)&&med(rF)>=1.2, c2=med(rD)>=0.9;
const g7A=pr.reduce((s,k)=>s+R['A'+k].ge7,0), g7B=pr.reduce((s,k)=>s+R['B'+k].ge7,0), c3=g7B>=0.8*g7A;
const L=['LA1','LA2','LB1','LB2'].every(r=>R[r]), c4=L&&(R.LB1.F+R.LB2.F)>=0.95*(R.LA1.F+R.LA2.F);
console.log('pair F ratios',rF.map(x=>x.toFixed(3)).join(' '),'median',med(rF).toFixed(3),'| every B above every A',Math.min(...Bs)>Math.max(...As));
console.log('pair deep ratios',rD.map(x=>x.toFixed(3)).join(' '),'median',med(rD).toFixed(3));
console.log('ge7 inputs: A',g7A,'B',g7B); if(L)console.log('#long: B',R.LB1.F+R.LB2.F,'A',R.LA1.F+R.LA2.F,((R.LB1.F+R.LB2.F)/(R.LA1.F+R.LA2.F)).toFixed(3));
console.log('rule:',{c1,c2,c3,c4}, (pr.length===4&&L)?(c1&&c2&&c3&&c4?'SHIP':'REMOVE'):'(not complete)');
