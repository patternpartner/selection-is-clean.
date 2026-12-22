// #572 amendment 1: per tick at matched CUMULATIVE field ticks. For a night B (default pn2) take legs L-2..L (default its last three);
// the window is [Ktot at end of leg L-3, Ktot at end of leg L]. The reference night A (default pn1) is read as piecewise-constant
// per-leg rates (field n - boot / field ticks of that leg), weighted by each A leg's ticks inside the window.
//   node lab/port/match-phonenight.js [B] [A] [L]
const fs=require('fs'),D=__dirname+'/out-phone/';
const legs=n=>{const L=fs.readFileSync(D+n+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}).filter(r=>r.slots);
  const out=[];let prevK=null;const prevT={};for(const r of L){let nw=0,tk=0;for(const s of r.slots){nw+=(s[3]|0)-(s[4]|0);tk+=(s[1]|0)-(prevT[s[0]]||0);prevT[s[0]]=s[1]|0;}
  const K=r.slots.reduce((a,s)=>a+(s[1]|0),0);out.push({leg:r.leg,K0:prevK===null?K-tk:prevK,K,nw,tk});prevK=K;}return out;};
const B=legs(process.argv[2]||'pn2'),A=legs(process.argv[3]||'pn1');const Lb=+(process.argv[4]||B[B.length-1].leg);
const bl=B.filter(x=>x.leg>Lb-3&&x.leg<=Lb),Ka=bl[0].K0,Kb=bl[bl.length-1].K;
const rateB=bl.reduce((a,x)=>a+x.nw,0)/bl.reduce((a,x)=>a+x.tk,0);
const Aok=A.filter(x=>x.leg>=3);   // A's leg 2 lacks leg 1's per-universe ticks (#571)
const hi=Math.min(Kb,Aok[Aok.length-1].K);let w=0,s=0;const used=[];
for(const x of Aok){const lo=Math.max(Ka,x.K0),up=Math.min(hi,x.K);if(up>lo){const r=x.nw/x.tk;w+=up-lo;s+=(up-lo)*r;used.push(x.leg+':'+(up-lo)+'@'+Math.round(r));}}
const rateA=s/w;console.log(JSON.stringify({B:{legs:bl.map(x=>x.leg),Ka,Kb,rate:Math.round(rateB),perLeg:bl.map(x=>Math.round(x.nw/x.tk))},
 A:{window:[Ka,hi],covered:w,legs:used,rate:Math.round(rateA)},ratio:+(rateB/rateA).toFixed(3),
 perHour:{B:Math.round(bl.reduce((a,x)=>a+x.nw,0)/bl.length/1320*3600),note:'mean n-boot per leg of B, per real hour'}},null,1));
