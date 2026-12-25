// #811(c): a saved universe with the cosmos ON; any carried trial put back; WARM ticks to fill the population window; then a law trial injected as the cosmos would make one; then TICKS more.
//   F=save.json INDEX=engine(.html) INJ=NAME:VALUE [LAW_FLOOR=0] WARM=600 TICKS=4000 EVERY=100 node replay3.js
const fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..','..','..');
const H=require(path.join(ROOT,'harness-env.js')); H.applyKnobs(globalThis); H(globalThis); if(process.env.LAW_FLOOR!==undefined)globalThis.__LAW_FLOOR=+process.env.LAW_FLOOR;
const r=JSON.parse(fs.readFileSync(process.env.F,'utf8')); globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/rp3.js'); m.filename='/tmp/rp3.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(p,g,W,T,E,INJ){ __popGenomeStr=g; const n=decodePopulation(p); let errs=0; let carried=null; if(__lawTrial){ const tr=__lawTrial; carried=tr.mech!==undefined?['mech',tr.mech]:[LAW_DECLARED[tr.idx].name,tr.from,tr.to]; try{ if(tr.mech!==undefined)mechSet(tr.mech,tr.from); else LAW_DECLARED[tr.idx].set(tr.from); }catch(_){} __lawTrial=null; }
  const live=()=>{ let a=0; for(let i=0;i<N;i++) if(palive[i])a++; return a; }; const step=()=>{ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.log(String(e&&e.stack||e).slice(0,300)); } };
  const LT=globalThis.__LAW_FLOOR; console.log(JSON.stringify({restored:n,carried,lawFloor:LT===undefined?'default':LT}));
  for(let t=0;t<W;t++)step();
  if(__lawTrial){ const tr=__lawTrial; try{ if(tr.mech!==undefined)mechSet(tr.mech,tr.from); else LAW_DECLARED[tr.idx].set(tr.from); }catch(_){} __lawTrial=null; console.log(JSON.stringify({warmTrialPutBack:true})); }
  const [nm,vs]=INJ.split(':'), idx=LAW_DECLARED.findIndex(x=>x.name===nm); if(idx<0)throw new Error('no law '+nm); const row=LAW_DECLARED[idx], from=+row.get(), to=+vs; row.set(to);
  __lawTrial={idx,from,to,startTick:tick|0,baseline:lawMean(),sum:0,n:0,viable:LAW_VIABLE,probation:LAW_PROBATION};
  console.log(JSON.stringify({injected:nm,from,to,baseline:+__lawTrial.baseline.toFixed(1),startTick:tick|0,window:__lawPop.length}));
  let minAlive=1e9;
  for(let t=0;t<=T;t++){ const a=live(); if(a<minAlive)minAlive=a; if(t%E===0) console.log(JSON.stringify({t,alive:a,law:+row.get().toPrecision(4),trial:__lawTrial?(__lawTrial.idx===idx?'injected':'other'):0,floor:__liveness['cosmos.lawFloor']|0,births:__cumBirths|0,dA:__cumDA|0,dP:__cumDP|0,errs})); step(); }
  console.log(JSON.stringify({end:true,minAlive,log:__lawLog.slice(-6),floor:__liveness['cosmos.lawFloor']|0})); };`,'/tmp/rp3.js');
globalThis.__T(r.p,r.g,+(process.env.WARM||600),+(process.env.TICKS||4000),+(process.env.EVERY||100),process.env.INJ); process.exit(0);
