// #368 - what does a RELOAD cost a TASKS world? A browser save holds the germline genome only (#352a): on reload every
// founder is spawned from the one saved program, and the population - its programs, its reads, the functions it computes - is
// gone. This replays that in node. One row every WIN ticks: alive, task and sun income, payments, functions paid in the window,
// exp(H) and income-weighted mean formula size of the window's income, and distinct programs among the living.
//   SEED=s TASKS=1 TICKS=12000 SAVEAT=4000,8000 SAVEDIR=d node lab/port/probe-reload.js > run.jsonl
//       writes d/<seed>_<tick>.genome: encodeGenome() at each SAVEAT tick, exactly what the browser stores
//   SEED=s TASKS=1 TICKS=4000 LOAD=d/<seed>_<tick>.genome node lab/port/probe-reload.js > reload.jsonl
//       boots a fresh engine from that genome the way a reload does (loadGenome reads location.hash)
// POP=1 (with SAVEAT) also writes d/<seed>_<tick>.pop: encodePopulation(), fingerprinted to that .genome (#368). POPLOAD=file hands it to
// the engine's own boot as storage key 'selection_pop', which is how the browser's shell hands it over.
// newToHistory: functions paid in the window that this universe had never been paid for, before its save (SEEN=file, written beside
// each .genome) or since this boot. everPaid: the size of that history.
// RESEED_AT=t RESEED=k: after tick t the random stream is replaced by one seeded from (SEED, k) - the same world in the same state with
// other draws: a perfect reload, the null band a real reload is judged against. PERTURB=pools,sun,words (any of them; with RESEED_AT)
// resets that piece of world state at tick RESEED_AT the way a reload does: every function pool to its cap, the sunlight field to
// its boot level, every creature's word file and publish record to a newborn's; repop puts every living creature through
// encodePopulation/decodePopulation in place, with all world state kept. Paired with the same RESEED k, an arm differs from
// its NULL only by the reset (#369).
// copies: op 225 lateral copies in the window (the engine's __on225 hook); desync: living creatures whose running program is not their
// genome's (#369); laws, lawKept, lawRevert: the engine's cumulative law proposals and verdicts, lawTrial: the law on probation (#371).
// DIAG=1 (#372) adds a {diag:tick} line per window: births asked for and how they were refused, prey and scavenge events, escape
// deaths, predation carriers, mean store, age and provision, the largest lineage's share, the two birth prices; #377 adds aim pulls
// (pull), mean amplitude (meanAmp) and aims held per creature (aims); #378 adds cosmos child launches (launch); #380 the adaptive refuge's floor and rate (refF, refRate).
// GLOBALS=__A=1,__B=0 (#377) sets those engine globals before boot; with LIVE_STACK=0 it adds LIVE flags back one group at a time.
// Reads counters and arrays; draws nothing. A row's tick is the engine's tick since THIS process booted.
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
if(process.env.LOAD) globalThis.location.hash='#'+fs.readFileSync(process.env.LOAD,'utf8').trim();
if(process.env.POPLOAD){ const pop=fs.readFileSync(process.env.POPLOAD,'utf8'); globalThis.localStorage.getItem=k=>k==='selection_pop'?pop:null; }   // the engine's own boot reads it (#368 popRestore)
if(process.env.GLOBALS) for(const kv of process.env.GLOBALS.split(",")){ const [k,v]=kv.split("="); globalThis[k]=(v!==undefined&&v!==""&&!isNaN(+v))?+v:v; }   // #377: GLOBALS=__NAME=v,... sets engine globals before boot (bisection; use LIVE_STACK=0 with GLOBALS=__X=1 to add one back)
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/reload-sim.js'); m.filename='/tmp/reload-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__R=function(ticks,WIN,saveAt,saveDir,seed,out,fs,path){ const prev=new Float64Array(TASK_NF), ever=new Uint8Array(TASK_NF); let li=tEv.income, ls=tEv.sun, lp=tEv.paid, errs=0, aSum=0, aN=0;
  if(process.env.POPLOAD) out(JSON.stringify({popBoot:(typeof __popBoot!=='undefined')?__popBoot:'engine has no #368', seenRestored:(typeof tSeenN!=='undefined')?tSeenN:null}));
  const GND=()=>{ if(typeof tG==='undefined'||tG===null)return null; let n=0, h=0x811c9dc5; for(let q=0;q<tG.length;q++){ if(tG[q])n++; h=Math.imul(h^tG[q],0x01000193); } return {cells:n, hash:(h>>>0).toString(16)}; };   /* #399: how many ground cells hold a function, and a hash of all of them */
  for(let T=0;T<TASK_NF;T++)prev[T]=tE[T*6];
  let copies=0, lastCopies=0; __on225=function(i,f){ if(f)copies++; };
  const DIAG=!!process.env.DIAG, DK=['repl.birth','birth.refused','birth.unprovisioned','birth.rationed','repl.prey','repl.scavenge','aim.pull','cosmos.launch'], dPrev={}; let escPrev=deathsByEscape;   /* #372 */   /* #369b: op 225's copies, from the engine's own hook; draws nothing */
  if(process.env.SEEN){ for(const T of JSON.parse(fs.readFileSync(process.env.SEEN,'utf8')))ever[T]=1; }   /* the functions this universe paid before its save */
  { let a=0; for(let i=0;i<N;i++) if(palive[i])a++; out(JSON.stringify({boot:true, tick:0, alive:a, loaded:!!process.env.LOAD, germLen:(genome.vmProgram||[]).length, ground:GND()})); }
  const RAT=+(process.env.RESEED_AT||0), RK=+(process.env.RESEED||0), PERT=process.env.PERTURB||'', SUN0=SUN_ON?sunField.slice():null;   /* the light field as this boot left it: full, which is what a reload hands back */
  for(let t=1;t<=ticks;t++){ if(RAT&&t===RAT+1&&RK){ let a=((+seed)*7919+RK*104729)>>>0; Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let x=Math.imul(a^a>>>15,1|a);x=x+Math.imul(x^x>>>7,61|x)^x;return((x^x>>>14)>>>0)/4294967296;}; out(JSON.stringify({reseeded:RAT, k:RK})); }
    globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.log(JSON.stringify({err:String(e&&e.stack||e).slice(0,300)})); }
    if(PERT&&t===RAT){ const P=PERT.split(','); if(P.includes('pools'))for(let T=0;T<TASK_NF;T++)tRes[T*6]=tCap[T*6]; if(P.includes('sun')&&SUN_ON)sunField.set(SUN0);
      if(P.includes('words'))for(let i=0;i<N;i++) if(palive[i])taskBirth(i);
      let rp=null; if(P.includes('repop')){   /* the creatures through the snapshot, the world untouched; keep_X puts group X back after it */
        const live=[]; for(let i=0;i<N;i++) if(palive[i]&&pGenome[i])live.push(i);
        const sl=(a,i,n)=>Array.from(a.subarray(i*n,i*n+n)), A=[['localRes',localRes,1],['collapse',collapse,1],['pBroadcast',pBroadcast,2],['pReflexHist',pReflexHist,REFLEX_DEPTH*2],['pReflexState',pReflexState,REFLEX_DIMS],['pReflexIdx',pReflexIdx,1],['pInteractionDensity',pInteractionDensity,1],['echox',echox,EL],['echoy',echoy,EL],['echoIdx',echoIdx,1],['clusterID',clusterID,1],['pMindW',pMindW,1],['pHomeX',pHomeX,1],['pHomeY',pHomeY,1]];
        if(TASKS_ON)A.push(['tW',tW,4],['tJ',tJ,4],['tDm',tDm,4],['tK',tK,16],['tLast',tLast,1],['tLastE',tLastE,1],['tLastJ',tLastJ,1],['tLastDm',tLastDm,1],['tLastK',tLastK,1],['tIc',tIc,1],['tPE',tPE,1],['tRd',tRd,4],['tRdE',tRdE,4],['tRdI',tRdI,1]);
        const old=live.map(i=>({lin:pLin[i],ph:phase[i],fr:freq[i],vx:vx[i],vy:vy[i],mode:pMode[i],g:pGenome[i],arr:A.map(([n,a,k])=>sl(a,i,k))}));
        const g=encodeGenome(), s=encodePopulation(popHash(g)); __popGenomeStr=g; const lid0=nextLineageID; rp=decodePopulation(s);
        for(let j=0;j<Math.min(N,old.length);j++){ const o=old[j];
          if(P.includes('keep_lin'))pLin[j]=o.lin; if(P.includes('keep_phase')){ phase[j]=o.ph; freq[j]=o.fr; } if(P.includes('keep_vel')){ vx[j]=o.vx; vy[j]=o.vy; }
          if(P.includes('keep_genome')){ pGenome[j]=o.g; pProg[j]=o.g.vmProgram; }
          if(P.includes('keep_arrays'))A.forEach(([n,a,k],q)=>a.set(o.arr[q],j*k)); if(P.includes('keep_mode'))pMode[j]=o.mode; }
        if(P.includes('unreg')){ const used=new Set(); for(let i=0;i<N;i++) if(palive[i])used.add(pLin[i]); let d=0; for(let l=lid0;l<nextLineageID;l++) if(!used.has(l)&&lineageRegistry.delete(l))d++; rp={restored:rp, unregistered:d}; } }
      out(JSON.stringify({perturbed:t, what:P, repop:rp})); }
    if(t%50===0){ let a=0; for(let i=0;i<N;i++) if(palive[i])a++; aSum+=a; aN++; }
    if(saveAt.includes(t)){ const g=encodeGenome(); fs.writeFileSync(path.join(saveDir,seed+'_'+t+'.genome'),g);
      let pl=-1; if(process.env.POP&&typeof encodePopulation==='function'){ const p=encodePopulation(popHash(g)); fs.writeFileSync(path.join(saveDir,seed+'_'+t+'.pop'),p); pl=p.length; }
      const seen=[]; for(let T=0;T<TASK_NF;T++) if(ever[T]||tE[T*6]>0)seen.push(T); fs.writeFileSync(path.join(saveDir,seed+'_'+t+'.seen'),JSON.stringify(seen));
      out(JSON.stringify({saved:t, ground:GND(), genomeLen:g.length, popLen:pl, everPaid:seen.length, tSeenN:(typeof tSeenN!=='undefined')?tSeenN:null})); }
    if(t%WIN) continue;
    let tot=0, H=0, ms=0, nf=0, fresh=0; const inc=[]; for(let T=0;T<TASK_NF;T++){ const d=tE[T*6]-prev[T]; prev[T]=tE[T*6]; if(d>0){ inc.push([T,d]); tot+=d; if(!ever[T]){ ever[T]=1; fresh++; } } }
    for(const [T,d] of inc){ const q=d/tot; H-=q*Math.log(q); ms+=q*TASK_SZ[T*48]; nf++; }
    // #392 ship: at five inputs a rebuild reassigns slots, so 'new to history' comes from the engine's lifetime set, not from per-slot ever[]
    if(typeof TASK_IN!=='undefined'&&TASK_IN===5){ if(globalThis.__p5s===undefined)globalThis.__p5s=tSeenBoot; fresh=tSeenN-globalThis.__p5s; globalThis.__p5s=tSeenN; }
    const progs=new Set(); let alive=0, rd=0, desync=0; for(let i=0;i<N;i++){ if(!palive[i])continue; alive++; if(pGenome[i]&&pProg[i]!==pGenome[i].vmProgram)desync++; const p=pProg[i]||[]; let k=''; let r=0; for(const x of p){ k+=x[0]+','+(x[1]|0)+','+(x[2]|0)+','+(x[3]|0)+';'; if(x[0]===TASK_OP0+3)r=1; } rd+=r; progs.add(k); }
    out(JSON.stringify({tick:t, alive, meanAlive:aN?Math.round(aSum/aN):alive, taskInc:+(tEv.income-li).toFixed(2), sunInc:+(tEv.sun-ls).toFixed(2), paid:tEv.paid-lp, fnPaid:nf, newToHistory:fresh, everPaid:(typeof TASK_IN!=='undefined'&&TASK_IN===5)?tSeenN:ever.reduce((a,b)=>a+b,0), slots:(typeof TASK_IN!=='undefined'&&TASK_IN===5)?tSlotN:undefined, full:(typeof TASK_IN!=='undefined'&&TASK_IN===5)?(tEv.full|0):undefined, rebuilds:(typeof TASK_IN!=='undefined'&&TASK_IN===5)?(tEv.rebuilds|0):undefined, expH:+Math.exp(H).toFixed(2), meanSz:+ms.toFixed(3), progs:progs.size, readCarried:rd, copies:copies-lastCopies, desync, laws:__liveness['cosmos.law']|0, lawKept:__liveness['cosmos.lawKept']|0, lawRevert:__liveness['cosmos.lawRevert']|0, lawTrial:__lawTrial&&__lawTrial.idx!==undefined?LAW_DECLARED[__lawTrial.idx].name:null}));
    if(DIAG){ const d={}; for(const k of DK){ const v=__liveness[k]|0; d[k.split('.').pop()]=v-(dPrev[k]|0); dPrev[k]=v; } let e=0,ag=0,pv=0,pr=0,am=0,na=0; const lin=new Map();
      for(let i=0;i<N;i++){ if(!palive[i])continue; e+=pE[i]; am+=amp[i]; { const _as=aimsOf(pGenome[i]); na+=_as?_as.length:0; } ag+=page[i]; pv+=pProvision[i]; lin.set(pLin[i],(lin.get(pLin[i])||0)+1); if((pProg[i]||[]).some(x=>x[0]===155))pr++; }
      let big=0; for(const v of lin.values()) if(v>big)big=v; const a=Math.max(1,alive);
      out(JSON.stringify({diag:t, ...d, esc:deathsByEscape-escPrev, pred155:pr, meanE:+(e/a).toFixed(3), meanAmp:+(am/a).toFixed(3), aims:+(na/a).toFixed(2), meanAge:Math.round(ag/a), meanProv:+(pv/a).toFixed(3), bigLin:+(big/a).toFixed(2), lineages:lin.size, BEC:+BIRTH_ENERGY_COST.toPrecision(4), refF:(typeof REPL_REFUGE_MODE!=='undefined'&&REPL_REFUGE_MODE===2)?+__refFloor.toFixed(3):null, refRate:(typeof REPL_REFUGE_MODE!=='undefined'&&REPL_REFUGE_MODE===2)?+__refRate.toFixed(4):null, PBC:+PROV_BIRTH_COST.toPrecision(4)})); escPrev=deathsByEscape; }
    li=tEv.income; ls=tEv.sun; lp=tEv.paid; aSum=0; aN=0; lastCopies=copies; } };`, m.filename);
if(!globalThis.TASKS_ON) console.error('warning: TASKS is off - set TASKS=1');
const saveAt=(process.env.SAVEAT||'').split(',').filter(Boolean).map(Number), saveDir=process.env.SAVEDIR||'.';
if(saveAt.length) fs.mkdirSync(saveDir,{recursive:true});
globalThis.__R(parseInt(process.env.TICKS||'4000',10), parseInt(process.env.WIN||'500',10), saveAt, saveDir, process.env.SEED||'1', s=>console.log(s), fs, path);
