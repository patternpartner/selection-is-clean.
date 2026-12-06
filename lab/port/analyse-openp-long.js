// #550: per leg of a long OPENP pair: union F at each leg's end, new in the leg, ticks, size-17+ of new, inputs held, ratio 30/50.
//   node lab/port/analyse-openp-long.js op1
const fs=require('fs'),N=process.argv[2]||'op1',D=__dirname+'/out-long/';
const rd=a=>fs.existsSync(D+N+'-'+a+'.jsonl')?fs.readFileSync(D+N+'-'+a+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(r=>r.F!==undefined):[];
const legs=a=>{const L={};for(const r of rd(a)){const g=L[r.leg]||(L[r.leg]={F:0,K:0,g17:0,n:0,last:null,first:null});if(!g.first)g.first=r;g.last=r;g.g17+=(r.D&&r.D.ge17)||0;g.n+=(r.D&&r.D.n)||0;}return L;};
const A=legs(30),B=legs(50);let pa=0,pb=0;
for(const l of Object.keys(A)){const a=A[l],b=B[l];if(!b)continue;const fa=a.last.F,fb=b.last.F;
 console.log('leg',l,'t',a.last.t,'| F30',fa,'F50',fb,'R',(fa/fb).toFixed(3),'| new30',fa-pa,'new50',fb-pb,'Rleg',((fa-pa)/(fb-pb)).toFixed(3),
  '| K30',a.last.K,'K50',b.last.K,'| ge17 30/50',(a.g17/Math.max(1,b.g17)).toFixed(3),'| A',a.last.A,b.last.A,'U',a.last.U,b.last.U,'| open30',JSON.stringify(a.last.OPEN.n),'open50',JSON.stringify(b.last.OPEN.n));pa=fa;pb=fb;}
