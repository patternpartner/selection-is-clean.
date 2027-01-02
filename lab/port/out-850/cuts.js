// #850 guard A/B: per kept save, the circuits' starts (world.ask.st: s = distinct starts, r = each circuit's start, 0 = never cut), inputs held (ni), list size (n). A cut between two readings shows as new start ids. node cuts.js save.json ...
const fs=require('fs'),path=require('path');
for(const f of process.argv.slice(2)){ const a=JSON.parse(JSON.parse(fs.readFileSync(f)).p).world.ask, st=a.st||{s:[],r:[]};
  const ids=st.s.map(x=>Array.isArray(x)?x[0]:x);
  console.log(JSON.stringify({f:path.basename(f,'.json'),ni:a.ni,n:a.n,circuits:st.r.length,withStart:st.r.filter(x=>x!==0).length,starts:ids.length,ids})); }
