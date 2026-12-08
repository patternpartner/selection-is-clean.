// Who dies, at what age and income, and how many birth requests meet how many free slots (read-only: no draws).
//   TASKS=1 TASK_N0=12 MIND=20 SEED=11 TICKS=6000 EVERY=500 node lab/port/probe-turnover.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/turn-sim.js'); m.filename='/tmp/turn-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;(function(){ const W={req:0,elig:0,free:0,passes:0,contest:0,dN:0,dAge:0,dInc:0,dTop:0,bN:0,bAge:0};
  const _rp=replRankPass; replRankPass=function(){ const n=replReq.length; if(n){ W.passes++; W.req+=n; let e=0; const bp=birthPrice(); for(let q=0;q<n;q++){ const i=replReq[q]; if(palive[i]&&pE[i]>=bp)e++; } W.elig+=e; W.free+=Math.max(0,CAP-N); if(e>CAP-N)W.contest++; } return _rp(); };
  const _dr=deathReturn; let incSorted=null; deathReturn=function(i){ W.dN++; W.dAge+=page[i]; const s=rScore(i); W.dInc+=s; if(incSorted){ let lo=0,hi=incSorted.length; while(lo<hi){ const md=(lo+hi)>>1; if(incSorted[md]<s)lo=md+1; else hi=md; } if(lo>=incSorted.length*0.75)W.dTop++; } return _dr(i); };
  const _rb=replBirth; replBirth=function(i){ W.bN++; W.bAge+=page[i]; return _rb(i); };
  globalThis.__T=function(ticks){ const EVERY=+(process.env.EVERY||500), T0=Date.now(); let errs=0;
    for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; if(t%50===1){ const a=[]; for(let i=0;i<N;i++)if(palive[i])a.push(rScore(i)); a.sort((x,y)=>x-y); incSorted=a; }
      try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,300)); }
      if(t%EVERY===0){ let al=0,ag=0,inc=0,earn=0; for(let i=0;i<N;i++)if(palive[i]){ al++; ag+=page[i]; const s=rScore(i); inc+=s; if(s>0.01)earn++; }
        console.log(JSON.stringify({t,alive:al,N,meanAge:+(ag/al).toFixed(0),meanInc:+(inc/al).toFixed(3),earners:+(earn/al).toFixed(2),
          reqPerPass:+(W.req/Math.max(1,W.passes)).toFixed(1),eligPerPass:+(W.elig/Math.max(1,W.passes)).toFixed(1),freePerPass:+(W.free/Math.max(1,W.passes)).toFixed(1),contestShare:+(W.contest/Math.max(1,W.passes)).toFixed(2),
          deaths:W.dN,ageAtDeath:+(W.dAge/Math.max(1,W.dN)).toFixed(0),incAtDeath:+(W.dInc/Math.max(1,W.dN)).toFixed(3),diedTopQuartile:+(W.dTop/Math.max(1,W.dN)).toFixed(2),births:W.bN,parentAge:+(W.bAge/Math.max(1,W.bN)).toFixed(0),seen:tSeenN,n:TASK_OPEN?oExport().n:5,ms:Date.now()-T0}));
        for(const k in W)W[k]=0; } } };
})();`, m.filename);
globalThis.__T(parseInt(process.env.TICKS||'6000',10));
