// PREREG-644.md: per pair, S over the last 10 minutes (sample 600 s to the end), whole-run S, z255, ticks, creatures, est.
const fs=require('fs'), O=__dirname;
const rd=f=>{ try{ return fs.readFileSync(O+'/'+f+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); }catch(e){ return null; } };
const z=r=>r.slots.reduce((x,s)=>x+(s[12].z255||0),0), est=r=>r.slots.reduce((x,s)=>x+(s[12].est||0),0), al=r=>Math.round(r.slots.reduce((x,s)=>x+s[2],0)/r.slots.length);
const n7=r=>Object.entries(r.OPEN.n).reduce((x,[k,v])=>x+(+k>=7?v:0),0);
const late=(L,t0)=>{ const i=L.findIndex(r=>r.t>=t0); return L.at(-1).S-L[i].S; };
const geo=a=>Math.exp(a.reduce((x,v)=>x+Math.log(v),0)/a.length);
const PFX=process.env.PFX||'s';
for(const [part,pairs,t0] of [['m',[1,2],600],['p',[1,2],600],['f',[1,2],540]]){ const L=[],W=[],Z=[],O7=[0,0];
  for(const k of pairs){ const a=rd(`${PFX}-${part}-a${k}`), b=rd(`${PFX}-${part}-b${k}`); if(!a||!b||!fs.existsSync(`${O}/${PFX}-${part}-a${k}.done`)||!fs.existsSync(`${O}/${PFX}-${part}-b${k}.done`))continue;
    const A=a.at(-1),B=b.at(-1); const l=late(b,t0)/late(a,t0), w=B.S/A.S, zz=z(B)/z(A); L.push(l); W.push(w); Z.push(zz); O7[0]+=n7(A); O7[1]+=n7(B);
    console.log(part+k,'late',l.toFixed(3),'whole',w.toFixed(3),'z255',zz.toFixed(3),'ticks',((B.K-b[0].K)/(A.K-a[0].K)).toFixed(3),'alive',al(A),al(B),'est',est(A),est(B),'7+',n7(A),n7(B)); }
  if(L.length) console.log(part,'geo late',geo(L).toFixed(3),'whole',geo(W).toFixed(3),'z255',geo(Z).toFixed(3),'7+ A/B',O7.join('/')); }
