// #492: rule the registered set by PREREG-norep.md. node lab/port/analyse-norep.js
const fs=require('fs'), D=__dirname+'/out-norep-set'; const last=f=>{ const L=fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse).filter(r=>r.F!==undefined&&r.t<=1230); return L[L.length-1]; };   // amendment: every pair at its sample nearest 1,200 s
const R=[], Z=[]; for(let k=1;k<=8;k++){ if(!fs.existsSync(`${D}/p${k}.done`))continue; const a=last(`${D}/p${k}-base.jsonl`), b=last(`${D}/p${k}-norep.jsonl`);
  const r=b.F/a.F, z=(b.D.ge17||0)/Math.max(1,a.D.ge17||0); R.push(r); Z.push(z); console.log(`pair ${k}: shipped ${a.F} (t ${a.t}) switch ${b.F} (t ${b.t}) ratio ${r.toFixed(3)} | size17+ ${a.D.ge17} vs ${b.D.ge17} ratio ${z.toFixed(3)}`); }
const med=a=>{ const s=a.slice().sort((x,y)=>x-y), n=s.length; return n?(n%2?s[n>>1]:(s[n/2-1]+s[n/2])/2):NaN; };
const ahead=R.filter(r=>r>1).length; console.log(`pairs ${R.length}, ahead ${ahead}, median ratio ${med(R).toFixed(3)}, median size17+ ratio ${med(Z).toFixed(3)}`);
const S=[]; const six=o=>Object.entries(o.OPEN.n).reduce((s,[n,c])=>s+(+n>=6?c:0),0); for(let k=1;k<=8;k++){ if(!fs.existsSync(`${D}/p${k}.done`))continue; const a=last(`${D}/p${k}-base.jsonl`), b=last(`${D}/p${k}-norep.jsonl`); S.push(six(b)/Math.max(1,six(a))); }
console.log(`median six-input ratio ${med(S).toFixed(3)}`);
if(R.length===8) console.log((med(R)>1&&ahead>=7&&med(Z)>=0.9&&med(S)>=0.8)?'SHIP':'REMOVED');
if(R.length>=2&&R[0]<0.75&&R[1]<0.75) console.log('FUTILITY STOP: pairs 1 and 2 both below 0.75 -> REMOVED');
for(let k=1;k<=8;k++){ if(!fs.existsSync(`${D}/p${k}.done`))continue; const a=last(`${D}/p${k}-base.jsonl`), b=last(`${D}/p${k}-norep.jsonl`); const six2=o=>Object.entries(o.OPEN.n).reduce((s,[n,c])=>s+(+n>=6?c:0),0); console.log(`pair ${k}: universes at 6+ inputs shipped ${six(a)} norep ${six(b)}; ticks ${(b.K/a.K).toFixed(2)}`); }
