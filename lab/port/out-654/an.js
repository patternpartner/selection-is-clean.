const fs=require('fs'); const arms=process.argv.slice(2);
for(const s of [11,12,13]){ const b=JSON.parse(fs.readFileSync(`base-s${s}.txt`,'utf8').trim().split('\n').pop());
  let line=`s${s} base zLo ${(b.ev.zLo/1e6).toFixed(2)}M seen ${(b.seen/1e6).toFixed(2)}M frac ${(b.ev.zLo/b.seen).toFixed(2)} |`;
  for(const a of arms){ const f=`${a}-s${s}.txt`; if(!fs.existsSync(f.replace('.txt','.done'))){line+=` ${a} -`;continue;} const r=JSON.parse(fs.readFileSync(f,'utf8').trim().split('\n').pop());
    line+=` ${a} zLo ${(r.ev.zLo/b.ev.zLo).toFixed(3)} seen ${(r.seen/b.seen).toFixed(3)} frac ${(r.ev.zLo/r.seen).toFixed(2)} n${r.open.n} |`; }
  console.log(line); }
