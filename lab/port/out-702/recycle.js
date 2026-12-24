// #805 (for #702): #601f's probe-recycle from a SAVED universe. Is late establishment fresh, or a re-find of a function the bounded
// lifetime set (TASK_SEENMAX) forgot? The shadow map starts at load (it cannot see what was forgotten before the save), so after a
// warm-up WARM ticks it counts, per 1,000-tick window, establishments of functions whose first payment in this run came before the
// window that established them (re) against ones first paid in it or never before (fresh). A re-find of a function forgotten BEFORE
// the load reads as fresh, so "re" is a LOWER bound. Boots like out-681/contest.js (localStorage {genome, population}). Draws nothing.
//   HOME=rec.json INDEX=lab/port/out-702/x-B.html TICKS=6000 WARM=2000 SEED=1 node lab/port/out-702/recycle.js
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'), E=process.env;
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const r=JSON.parse(fs.readFileSync(E.HOME,'utf8')); const store={selection_genome:r.g,selection_pop:r.p};
globalThis.localStorage={getItem:k=>k in store?store[k]:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(E.INDEX||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const M=require('module'), m=new M('/tmp/recycle-sim.js'); m.filename='/tmp/recycle-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks,warm){ let errs=0; const first=new Map(), done=new Set(); let fresh=0, re=0, reD=0, freshD=0; const t0=tick;
  const b0=typeof __popBoot!=='undefined'?__popBoot:null; console.log(JSON.stringify({boot:b0&&{restored:b0.restored,why:b0.why},tick0:t0,inputs:tNin,seen:tSeenN}));
  __taskOnPay=function(i,T,kD){ const k=tKey[T]; if(!first.has(k))first.set(k,tick); };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if((tick-t0)%1000===1){ let wf=0, wr=0; const live=t>warm;
      for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T]>=0)continue; const k=tKey[T]; if(done.has(k))continue; done.add(k); if(!live)continue;
        const bw=-tBW[T]-1, f=first.get(k); const isRe=f!==undefined&&f<bw*1000; if(isRe){ re++; wr++; if(TASK_SZ[T]>8)reD++; } else { fresh++; wf++; if(TASK_SZ[T]>8)freshD++; } }
      console.log(JSON.stringify({t:tick-t0,live,est:tEv.est|0,fresh,re,freshD,reD,winFresh:wf,winRe:wr,seen:tSeenN,shadow:first.size,inputs:tNin,alive:N,errs})); } } };`,'/tmp/recycle-sim.js');
globalThis.__P(+E.TICKS||6000,+E.WARM||2000);
