// #650: grade of new functions by window, against a random 12-input table (3,805, #542). Bins of 380.5 (a tenth of noise).
const fs=require('fs');
for(const n of process.argv.slice(2)){ const f='lab/port/out-650/'+n+'.txt'; if(!fs.existsSync(f))continue; const L=fs.readFileSync(f,'utf8').trim().split('\n');
  const H=JSON.parse(L[L.length-2]), r=JSON.parse(L[L.length-1]); const agg={};
  for(const [t,h] of H){ const w=Math.ceil(t/500)*500; agg[w]=agg[w]||new Array(12).fill(0); h.forEach((v,i)=>agg[w][i]+=v); }
  console.log('==',n,'seen',r.seen,'outs',r.ev.outs,'digest',r.digest);
  for(const w of Object.keys(agg)){ const h=agg[w], N=h.reduce((a,b)=>a+b,0); let m=0; h.forEach((v,i)=>m+=v*(i+0.5)*380.5); m/=N;
    const lo=h.slice(0,5).reduce((a,b)=>a+b,0), hi=h.slice(8).reduce((a,b)=>a+b,0);
    console.log(' t<='+w,'new',N,'mean~',(m/3805).toFixed(2),'struct(<0.5)',lo,'('+(lo/N).toFixed(2)+')','near-noise(>=0.8)',(hi/N).toFixed(2)); } }
