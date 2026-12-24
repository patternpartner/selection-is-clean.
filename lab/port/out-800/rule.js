// #800: #701's three model reads, as registered (lab/port/out-701/PREREG-model.md).
const fs=require('fs'),S=[21,22,23,24,25,26];
const rd=(g,m,s)=>fs.readFileSync(`${__dirname}/g${g}-m${m}-s${s}.txt`,'utf8').trim().split('\n').map(l=>({top:+l.match(/top level +(\d+)/)[1],does:+l.match(/a creature does ([\d.]+)/)[1],best:+l.match(/best working (\d+)/)[1],mast:+l.match(/mastered +(\d+)/)[1]}));
let a=0,b=0,c=0;
for(const s of S){ const n0=rd(100,0,s),n1=rd(100,1,s),L0=rd(1000,0,s),L2=rd(1000,2,s),L1=rd(1000,1,s);
  const d0=n0[9].does,d1=n1[9].does, ok1=d0>=10&&d0>=5*Math.max(d1,1e-9); if(ok1)a++;
  const gd=L0[9].does/L0[4].does, gb=L0[9].best/L0[4].best, ok2=gd>=1.2&&gb>=1.2; if(ok2)b++;
  const ok3=L0[9].top>L2[9].top; if(ok3)c++;
  console.log(`seed ${s} | night: MODE0 does ${d0} MODE1 ${d1} ${ok1?'ok':'-'} | ten nights MODE0 does ${L0[4].does}->${L0[9].does} (${gd.toFixed(2)}) best ${L0[4].best}->${L0[9].best} (${gb.toFixed(2)}) ${ok2?'ok':'-'} | top MODE0 ${L0[9].top} MODE2 ${L2[9].top} MODE1 ${L1[9].top} ${ok3?'ok':'-'} | top by tenth MODE0 ${L0.map(x=>x.top).join(',')}`); }
console.log(`A NIGHT IS ENOUGH: ${a}/6 ${a==6?'PASS':'FAIL'}   GROWTH GOES ON: ${b}/6 ${b>=5?'PASS':'FAIL'}   STEPPING STONES MATTER: ${c}/6 ${c>=5?'YES':'NO'}`);
