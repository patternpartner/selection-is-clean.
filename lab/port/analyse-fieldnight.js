// #576: per leg. TICKS ARE COUNTED WITHIN THE LEG (last sample less first, x n/(n-1)): a reload restores each universe's last save,
// which in a mature field is hundreds of ticks behind where the previous leg ended (the rollback #565 also showed), so a count across
// legs (total ticks less the last leg's) undercounts this load's ticks 2-3x and inflates every per-tick figure.
// #576: per leg of a default-field night (out-long/NAME.jsonl, full samples every minute). The last sample of each leg gives, summed over
// universes: S = n - boot, ticks this leg (total ticks less the last leg's), ev counters since boot; per-minute samples give each
// universe's alive (min over the leg, mean for creature-ticks). Reports per tick, outputs per creature-tick, paid per creature per
// epoch (50 ticks), gNew/outs, full/outs, inputs held, universes under 1,000 for the whole leg, F, memory.   node analyse-fieldnight.js [fn1]
const fs=require('fs'),D=__dirname+'/out-long/',N=process.argv[2]||'fn1';
const L=fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.slots&&r.leg);
const legs={};for(const r of L)(legs[r.leg]=legs[r.leg]||[]).push(r);const prevT={};let prevF=null;
for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const R=legs[l],z=R[R.length-1];const al={};
 for(const r of R)for(const s of r.slots){const a=al[s[0]]=al[s[0]]||[];a.push(s[2]|0);}
 let S=0,tk=0,ct=0,outs=0,paid=0,gnew=0,full=0,under=0;const nIn={};
 const first={};for(const s of R[0].slots)first[s[0]]=s[1]|0;const kn=R.length;
 for(const s of z.slots){const across=(s[1]|0)-(prevT[s[0]]||0);prevT[s[0]]=s[1]|0;const t=kn>1?Math.round(((s[1]|0)-(first[s[0]]||0))*kn/(kn-1)):across;S+=(s[3]|0)-(s[4]|0);tk+=t;const a=al[s[0]]||[0];
  ct+=t*a.reduce((x,y)=>x+y,0)/a.length;if(Math.max(...a)<1000)under++;const e=s[12]||{};outs+=e.outs||0;paid+=e.paid||0;gnew+=e.gNew||0;full+=e.full||0;
  nIn[s[10]]=(nIn[s[10]]||0)+1;}
 let mem=0;const mf=D+N+'-leg'+l+'.mem';if(fs.existsSync(mf))for(const x of fs.readFileSync(mf,'utf8').split('\n')){const m=x.match(/total=(\d+)/);if(m)mem=Math.max(mem,+m[1]);}
 console.log('leg',l,'U',z.slots.length,'S',(S/1e6).toFixed(1)+'M','ticks',tk,'perTick',Math.round(S/Math.max(1,tk)),'outs/ct',(outs/Math.max(1,ct)).toFixed(2),
  'paid/cr/epoch',(paid/Math.max(1,ct)*50).toFixed(1),'gNew/outs',(gnew/Math.max(1,outs)).toFixed(3),'full/outs',(full/Math.max(1,outs)).toFixed(3),
  'inputs',JSON.stringify(nIn),'under1000',under,'F',z.F,'dF',prevF===null?'':z.F-prevF,'memMB',mem);prevF=z.F;}
