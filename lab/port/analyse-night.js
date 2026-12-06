// #551: per leg of a long field alone: new functions, ticks, per tick, mean size of new, inputs held, universes at 12 and when the
// first reached 12, renderer peak.   node lab/port/analyse-night.js ln1
const fs=require('fs'),N=process.argv[2]||'ln1',D=__dirname+'/out-long/';
const R=fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(r=>r.F!==undefined);
const L={};let first12=null;for(const r of R){const g=L[r.leg]||(L[r.leg]={n:0,sz:0,last:null});g.last=r;if(r.D&&r.D.n){g.n+=r.D.n;g.sz+=r.D.n*r.D.mean;}
 if(first12===null&&r.OPEN&&r.OPEN.n&&r.OPEN.n['12'])first12=r.t;}
let pF=0,pK=0;for(const l of Object.keys(L).sort((a,b)=>a-b)){const z=L[l].last,mf=D+N+'-leg'+l+'.mem';
 const mem=fs.existsSync(mf)?Math.max(0,...fs.readFileSync(mf,'utf8').split('\n').map(x=>+(x.match(/total=(\d+)/)||[0,0])[1])):'';
 const nF=z.F-pF,nK=z.K-pK;console.log('leg',l,'t',z.t,'F',z.F,'new',nF,'ticks',nK,'perTick',(nF/Math.max(1,nK)).toFixed(1),'meanSz',(L[l].sz/Math.max(1,L[l].n)).toFixed(1),
  'U',z.U,'A',z.A,'open',JSON.stringify(z.OPEN&&z.OPEN.n),'at12',(z.OPEN&&z.OPEN.n&&z.OPEN.n['12'])||0,'memPeakMB',mem);pF=z.F;pK=z.K;}
console.log('first universe at 12 inputs: t =',first12);
