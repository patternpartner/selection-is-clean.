const fs=require('fs'); const W=process.argv[2]||'phone';
for(const s of [11,12,13]) for(const a of ['intact','far','ground','echo','deaf']){ const f=__dirname+'/'+W+'-'+a+'-s'+s+'.json'; if(!fs.existsSync(f))continue;
  const L=fs.readFileSync(f,'utf8').trim().split('\n'); let r,t; try{ r=JSON.parse(L[0]); t=JSON.parse(L[1]).secs; }catch(e){ console.log(a,s,'unreadable'); continue; } const e=r.ev||{};
  console.log(W,'s'+s,a.padEnd(7),'alive',r.alive,'S',r.seen,'zQ',e.zQ,'outs',e.outs,'paid',e.paid,'readHits',e.readHits,'gReads',e.gReads,'secs',Math.round(t),'errs',r.errs); }
