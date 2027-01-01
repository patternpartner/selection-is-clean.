// #805 (for #702): #601f's probe-recycle from a SAVED universe. Is late establishment fresh, or a re-find of a function the bounded
// lifetime set (TASK_SEENMAX) forgot? A probe bitset over the 2^32 function keys remembers every key paid since LOAD; a pay that is new to
// the bounded set (tSeenN rises) is a (re)birth, marked "re" if the probe had seen the key paid earlier in this run. An establishment
// is fresh, re, or unknown (born before the load). Re-finds of functions forgotten before the load read as fresh: "re" is a LOWER
// bound. Keys are 32-bit, so the bitset itself has no false positives beyond key collisions. Boots like out-681/contest.js. Draws nothing.
//   HOME=rec.json INDEX=lab/port/out-702/x-B.html TICKS=6000 SEED=1 TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 node lab/port/out-702/recycle.js
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'), E=process.env;
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const r=JSON.parse(fs.readFileSync(E.HOME,'utf8')); const store={selection_genome:r.g,selection_pop:r.p};
globalThis.localStorage={getItem:k=>k in store?store[k]:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(E.INDEX||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const M=require('module'), m=new M('/tmp/recycle-sim.js'); m.filename='/tmp/recycle-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){ let errs=0; const Z=1<<29, seen=new Uint8Array(Z), obs=new Uint8Array(Z), reB=new Uint8Array(Z);
  let fresh=0, re=0, reD=0, freshD=0, unk=0, setBits=0, firsts=0, refinds=0, prevN=tSeenN; const done=new Set();
  const b0=typeof __popBoot!=='undefined'?__popBoot:null; console.log(JSON.stringify({boot:b0&&{restored:b0.restored,why:b0.why},inputs:tNin,seen:tSeenN}));
  for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]<0)done.add(tKey[T]>>>0); }
  if(!${JSON.stringify(E.NOHOOK||'')})__taskOnPay=function(i,T,kD){ const k=tKey[T]>>>0, B=k>>>3, m=1<<(k&7), had=(seen[B]&m)!==0;
    if(tSeenN!==prevN){ prevN=tSeenN; firsts++; obs[B]|=m; if(had){ reB[B]|=m; refinds++; } else reB[B]&=~m; }   /* a pay new to the bounded lifetime set: a (re)birth */
    if(!had){ seen[B]|=m; setBits++; } };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(t%1000===0){ let wf=0, wr=0, wu=0;
      for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]>=0)continue; const k=tKey[T]>>>0; if(done.has(k))continue; done.add(k); const B=k>>>3, m=1<<(k&7);
        if(!(obs[B]&m)){ unk++; wu++; continue; } if(reB[B]&m){ re++; wr++; if(TASK_SZ[T*48]>8)reD++; } else { fresh++; wf++; if(TASK_SZ[T*48]>8)freshD++; } }
      console.log(JSON.stringify({t,est:tEv.est|0,estD:tEv.estD|0,fresh,re,freshD,reD,unknown:unk,win:[wf,wr,wu],firsts,refinds,bits:setBits,fp:+(setBits/4294967296).toFixed(4),inputs:tNin,errs})); } } };`,'/tmp/recycle-sim.js');
globalThis.__P(+E.TICKS||6000);
