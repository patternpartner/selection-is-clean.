;{ const _s=askSave; askSave=function(){ /* #764 check (measuring session): the MASTERED asks on each region's list, and every ask on the list, as JSON numbers.  DUMP=file PATCH=this LEGS=1 TICKS=0 RELOAD=0 node lab/port/ask-sim.js engine.html save.json */
  const o={look:askLook,mast:[],all:[]}; for(let g=0;g<ASK_RG;g++){ const B=g*ASK_M, m=[], a=[]; for(const y of askAt[g].keys()){ a.push(y); const k=askAt[g].get(y); if(k!==undefined&&k>=0&&askMast[B+k]>0)m.push(y); } o.mast.push(m); o.all.push(a); }
  require_('fs').writeFileSync(process_.env.DUMP,JSON.stringify(o)); return _s(); }; }
