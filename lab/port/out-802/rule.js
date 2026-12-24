// #802: #701's TALLEST reads (lab/port/out-701/PREREG-tall.md). Pick = MODE=0 OLDG=20 (design mean TALLEST, last five tenths, 40.1).
const fs=require('fs'),S=[41,42,43,44,45,46],m=a=>a.reduce((s,x)=>s+x,0)/a.length;
const rd=(n,s)=>fs.readFileSync(`${__dirname}/x-${n}-s${s}.txt`,'utf8').trim().split('\n').map(l=>({tall:+l.match(/tallest (\d+)/)[1],top:+l.match(/top level +(\d+)/)[1],does:+l.match(/a creature does ([\d.]+)/)[1]}));
let a=0,b=0; for(const s of S){ const p=rd('pick',s),z=rd('base',s),d=rd('drift',s), late=m(p.slice(7).map(r=>r.tall)), mid=m(p.slice(2,5).map(r=>r.tall)), zl=m(z.slice(7).map(r=>r.tall)), g=late>=1.2*mid, o=late>zl; if(g)a++; if(o)b++;
  console.log(`seed ${s} | pick TALLEST ${p.map(r=>r.tall).join(',')} (3-5 ${mid.toFixed(1)}, 8-10 ${late.toFixed(1)}, ${(late/mid).toFixed(2)}) ${g?'grows':'-'} | base ${z.map(r=>r.tall).join(',')} (8-10 ${zl.toFixed(1)}) ${o?'above':'-'} | drift ${d.map(r=>r.tall).join(',')} | top pick ${p[9].top} base ${z[9].top} drift ${d[9].top} | does ${p[9].does} / ${z[9].does} / ${d[9].does}`); }
console.log(`1.2x on ${a}/6, above base ${b}/6 -> HARDER THINGS, AND GOING ON: ${a>=5&&b>=5?'PASS':'FAIL'}`);
