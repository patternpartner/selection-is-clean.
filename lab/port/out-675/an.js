// #675: per leg, both arms: ticks, new functions, structure and rates per real minute, B/A
const fs=require('fs'); const D=__dirname; const rd=f=>{ if(!fs.existsSync(f))return null; const R=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); return R[R.length-1]||null; };
const prev={A:{},B:{}};
for(let L=1;L<=20;L++){ const o={}; for(const a of ['A','B']){ const b=rd(D+'/'+a+'-leg'+L+'.jsonl'); if(!b)continue; const s=k=>b.slots.reduce((t,x)=>t+((x[12]&&x[12][k])||0),0); let dt=0; b.slots.forEach(x=>{ dt+=x[1]-(prev[a][x[0]]||0); prev[a][x[0]]=x[1]; });
    o[a]={t:b.t,K:dt,zN:s('zN'),zLo:s('zLo'),zQ:s('zQ'),paid:s('paid'),outs:s('outs'),est:s('est'),alive:Math.min(...b.slots.map(x=>x[2])),n:b.slots.map(x=>x[10]).join('/')}; console.log(L,a,JSON.stringify(o[a])); }
  if(o.A&&o.B)console.log(L,'B/A',['K','zN','zLo','zQ','est'].map(k=>k+' '+(o.B[k]/Math.max(1,o.A[k])).toFixed(3)).join('  '),' per tick zN',((o.B.zN/o.B.K)/(o.A.zN/o.A.K)).toFixed(3),'zQ',((o.B.zQ/o.B.K)/(o.A.zQ/o.A.K)).toFixed(3)); }
