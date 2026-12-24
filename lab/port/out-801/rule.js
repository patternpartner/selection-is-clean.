// #801: #701's height reads (lab/port/out-701/PREREG-height.md). Design picked OLDG=20 (mean last top 19.5).
const fs=require('fs'),S=[31,32,33,34,35,36],G=20;
const rd=(m,g,s)=>fs.readFileSync(`${__dirname}/x-m${m}-g${g}-s${s}.txt`,'utf8').trim().split('\n').map(l=>({top:+l.match(/top level +(\d+)/)[1],does:+l.match(/a creature does ([\d.]+)/)[1],best:+l.match(/best working (\d+)/)[1]}));
let a=0,b=0,d0=0,dg=0;
for(const s of S){ const z=rd(0,0,s),x=rd(0,G,s),y=rd(2,G,s), up=x[9].top>x[4].top, ov=x[9].top>z[9].top; if(up)a++; if(ov)b++; d0+=z[9].does; dg+=x[9].does;
  console.log(`seed ${s} | OLDG=${G} top by tenth ${x.map(r=>r.top).join(',')} ${up?'up':'-'} | OLDG=0 ${z.map(r=>r.top).join(',')} ${ov?'above':'-'} | MODE=2 g${G} ${y.map(r=>r.top).join(',')} | does g${G} ${x[9].does} g0 ${z[9].does} m2 ${y[9].does}`); }
const r=dg/d0; console.log(`last above fifth: ${a}/6; last above OLDG=0: ${b}/6; does ratio (mean) ${r.toFixed(3)} -> THE LADDER GROWS TALLER: ${a>=5&&b>=5&&r>=0.8?'PASS':'FAIL'}`);
