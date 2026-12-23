// Outputs per creature-tick per universe, by inputs held, from chained legs (ev counters cover one load = one leg).  node width-eff.js <arm-prefix...>
// Slot columns: 1 the universe s lifetime ticks (differenced across legs), 2 alive, 10 inputs held, 12 ev (counters this load). A universe counts in a leg only if its inputs held were the same at the end of the previous leg.
const fs=require('fs'); const B={};
const last=f=>{ if(!fs.existsSync(f))return null; const R=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); return R.length?R[R.length-1]:null; };
for(const pre of process.argv.slice(2)){ for(let L=2;L<=8;L++){ const a=last(pre+'-leg'+(L-1)+'.jsonl'), b=last(pre+'-leg'+L+'.jsonl'); if(!a||!b)continue; const P=new Map(a.slots.map(x=>[x[0],x]));
  for(const x of b.slots){ const p=P.get(x[0]); if(!p||!x[12]||x[10]!==p[10])continue; const dt=x[1]-p[1]; if(dt<=50||x[2]<50)continue; const k=x[10];
    const s=B[k]||(B[k]={ct:0,o:0,p:0,q:0,n:0}); s.ct+=dt*x[2]; s.o+=x[12].outs||0; s.p+=x[12].paid||0; s.q+=x[12].zQ||0; s.r=(s.r||0)+(x[12].runs||0); s.st=(s.st||0)+(x[12].steps||0); s.c=(s.c||0)+(x[12].capped||0); s.n++; } } }
for(const n of Object.keys(B).sort((a,b)=>a-b)){ const s=B[n]; console.log('inputs',n,'universe-legs',s.n,'outs/ct',(s.o/s.ct).toFixed(2),'paid/ct',(s.p/s.ct).toFixed(2),'zQ/ct',(s.q/s.ct).toFixed(3),'runs/ct',(s.r/s.ct).toFixed(3),'steps/run',(s.st/s.r).toFixed(1),'capped/run',(s.c/s.r).toFixed(3),'outs/run',(s.o/s.r).toFixed(2)); }
