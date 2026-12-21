// #571: per leg of a #long phone night (pn1.jsonl, final samples only under JANK=1): union F gained, ticks per universe this leg (total
// ticks at the leg's last minute minus its first, from the per-minute K and from the slots), new per tick, alive, inputs, restored, popMs,
// ev (paid/refused/trivial/dirty/overflow, since boot = this leg), and whole-browser memory peak/end from pnN-legL.mem.
//   node lab/port/analyse-phonenight.js [name]
const fs=require('fs'),D=__dirname+'/out-phone/',N=process.argv[2]||'pn1';
const L=fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}});
let prevF=0;const legs={};for(const r of L){if(!r.leg)continue;const g=legs[r.leg]=legs[r.leg]||{K:[],fin:null};if(r.K!==undefined&&!r.slots)g.K.push(r.K);if(r.slots)g.fin=r;}
for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const g=legs[l],f=g.fin;let mem='';const mf=D+N+'-leg'+l+'.mem';
 if(fs.existsSync(mf)){const t=fs.readFileSync(mf,'utf8').trim().split('\n').map(x=>{const m=x.match(/^(\d+) total=(\d+) (\d+):/);return m?[+m[1],+m[2],+m[3]]:null}).filter(Boolean);
  if(t.length)mem='mem peak '+Math.max(...t.map(x=>x[1]))+' end '+t[t.length-1][1]+' renderer peak '+Math.max(...t.map(x=>x[2]));}
 if(!f){console.log('leg',l,'NO FINAL READ',g.K.length?'ticks~'+(g.K[g.K.length-1]-g.K[0]):'',mem);continue;}
 const tk=f.slots.reduce((s,x)=>s+(x[1]|0),0),dF=f.F-prevF;prevF=f.F;
 const ev=k=>f.slots.reduce((s,x)=>s+((x[12]||{})[k]||0),0);
 console.log('leg',l,'F',f.F,'dF',dF,'Ktot',f.K,'perMinK',g.K.length?(g.K[g.K.length-1]-g.K[0]):null,'alive',f.slots.map(x=>x[2]).join('/'),'n',f.slots.map(x=>x[10]).join('/'),
  'restored',f.slots.map(x=>x[6]).join('/'),'popMs',f.slots.map(x=>x[9]).join('/'),'ticks',f.slots.map(x=>x[0]+':'+x[1]).join(' '),
  'paid',ev('paid'),'refused',ev('refused'),'trivial',ev('trivial'),'dirty',ev('dirty'),'overflow',ev('overflow'),'idbMB',f.J&&f.J.idb?(f.J.idb.total/1e6).toFixed(1):'',mem);}
// The union above is NOT the measure under JANK=1: one read per leg, capped at RCAP (1,000,000) records per universe, so F gains ~3M a leg
// whatever the world finds (incrCheck "checked 3000000" every leg). The world's own count is slot [3] n (tSeenN, the universe's lifetime
// distinct paid functions) less [4] boot (what the reload restored, bounded by TASK_SEENMAX): new to the universe this leg, which also
// counts re-finds of what the bounded set forgot (#601f). Per universe per leg: ticks this leg (total ticks less the last leg's) and new/tick.
{const prev={};console.log('--- per universe: new this leg (n - boot), ticks this leg, new per tick');
 for(const l of Object.keys(legs).map(Number).sort((a,b)=>a-b)){const f=legs[l].fin;if(!f)continue;const row=[];let sn=0,st=0;
  for(const s of f.slots){const u32=x=>{x=+x||0;return x<0?x+4294967296:x;},nw=u32(s[3])-u32(s[4]),tk=(s[1]|0)-(prev[s[0]]||0);prev[s[0]]=s[1]|0;sn+=nw;st+=tk;row.push(s[0]+' '+(nw/1e6).toFixed(1)+'M/'+tk+'='+(tk?Math.round(nw/tk):'-'));}
  console.log('leg',l,row.join('  '),' field',(sn/1e6).toFixed(1)+'M/'+st+'='+Math.round(sn/Math.max(1,st)));}}
