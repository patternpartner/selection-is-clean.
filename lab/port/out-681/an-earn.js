// node an-earn.js LABEL...   geometric mean over homes and seeds, per universe
const fs=require('fs'),D=__dirname+'/',U=['collective','u0','u1'],gm=a=>Math.exp(a.reduce((s,x)=>s+Math.log(x),0)/a.length); const rd=n=>{ try{ return JSON.parse(fs.readFileSync(D+n+'.json')); }catch(e){ return null; } };
for(const L of process.argv.slice(2)){ const all=[]; for(const u of U){ const g=k=>['X','Y'].flatMap(h=>[1,2].map(s=>rd(L+'-e'+h+'-'+u+'-'+s))).filter(r=>r&&!r.errs).map(r=>r.earn[1][k]), e=g('perCreature'), z=rd(L+'-enull-'+u+'-1');
    if(!e.length)continue; all.push(gm(e)); console.log(L,u.padEnd(10),'earns',gm(e).toFixed(3),'('+e.join(' ')+')','payments',gm(g('payments')).toFixed(3),'each',gm(g('each')).toFixed(3),'null',z?z.earn[1].perCreature:'-','runs',e.length); }
  if(all.length)console.log(L,'GEO',gm(all).toFixed(3),'of',all.length,'universes'); }
