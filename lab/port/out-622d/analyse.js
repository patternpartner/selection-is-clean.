// applies PREREG.md's rule as written
const fs=require('fs'),O=__dirname;
function mat(r){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(f)||!fs.existsSync(O+'/'+r+'.done'))return null; const L=fs.readFileSync(f,'utf8').trim().split('\n').filter(Boolean).map(JSON.parse).filter(x=>x.slots);
  const z=L.find(x=>x.final), a=L[0]; if(!z)return null; const A={}; for(const s of a.slots)A[s[0]]=s; let nw=0,z255=0,tk=0; for(const s of z.slots){ nw+=(s[3]|0)-(s[4]|0); tk+=(s[1]|0)-(s[5]|0); z255+=((s[12]&&s[12].z255)||0)-((A[s[0]]&&A[s[0]][12]&&A[s[0]][12].z255)||0); }
  return {nw,z255,tk,host:fs.readFileSync(O+'/'+r+'.host','utf8').split('\n')[0].replace(/.*:\s*/,'')}; }
function fr(r){ const f=O+'/'+r+'.jsonl'; if(!fs.existsSync(O+'/'+r+'.done'))return null; const z=fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse).filter(x=>x.F!==undefined&&x.final)[0]; return z?{F:z.F}:null; }
const R={}; for(const r of ['A2h','C2h','C3h','A3h','C4h','A4h'])R[r]=mat(r); for(const r of ['LA1h','LC1h','LC2h','LA2h'])R[r]=fr(r); for(const r in R)console.log(r,R[r]?JSON.stringify(R[r]):'-');
const As=['A2h','A3h','A4h'].filter(r=>R[r]),Cs=['C2h','C3h','C4h'].filter(r=>R[r]),mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
if(As.length&&Cs.length){ const c1=Math.min(...Cs.map(r=>R[r].nw))>Math.max(...As.map(r=>R[r].nw))&&mean(Cs.map(r=>R[r].nw))/mean(As.map(r=>R[r].nw))>=1.10;
  const zr=mean(Cs.map(r=>R[r].z255))/mean(As.map(r=>R[r].z255)), c2=zr>=0.9; console.log('count C/A',(mean(Cs.map(r=>R[r].nw))/mean(As.map(r=>R[r].nw))).toFixed(3),'every C above every A',Math.min(...Cs.map(r=>R[r].nw))>Math.max(...As.map(r=>R[r].nw)),'z255 C/A',zr.toFixed(3),'per tick C/A',(mean(Cs.map(r=>R[r].nw/R[r].tk))/mean(As.map(r=>R[r].nw/R[r].tk))).toFixed(3));
  const L=['LA1h','LC1h','LC2h','LA2h'].every(r=>R[r]), c4=L&&(R.LC1h.F+R.LC2h.F)>=0.95*(R.LA1h.F+R.LA2h.F); if(L)console.log('#long C/A',((R.LC1h.F+R.LC2h.F)/(R.LA1h.F+R.LA2h.F)).toFixed(3));
  console.log('rule',{c1,c2,c4},(As.length===3&&Cs.length===3&&L)?(c1&&c2&&c4?'SHIP':'DEFAULTS STAY'):'(not complete)'); }
