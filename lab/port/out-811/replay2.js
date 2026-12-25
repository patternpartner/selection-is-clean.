// #811(b): run a saved universe on with one law set and every other law held (LAWMUT=0), and watch the living.   F=save.json INDEX=engine.html [LAW=NAME VAL=x] TICKS=4000 EVERY=100 LAWMUT=0 node replay2.js
const fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..','..','..');
const H=require(path.join(ROOT,'harness-env.js')); H.applyKnobs(globalThis); H(globalThis); const r=JSON.parse(fs.readFileSync(process.env.F,'utf8'));
globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/rp2.js'); m.filename='/tmp/rp2.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(p,g,T,E,LAW,VAL){ __popGenomeStr=g; const n=decodePopulation(p); let errs=0; let carried=null; if(__lawTrial){ const tr=__lawTrial; carried=tr.mech!==undefined?['mech',tr.mech,tr.from,tr.to]:[LAW_DECLARED[tr.idx].name,tr.from,tr.to]; try{ if(tr.mech!==undefined)mechSet(tr.mech,tr.from); else LAW_DECLARED[tr.idx].set(tr.from); }catch(_){} __lawTrial=null; } const row=LAW?LAW_DECLARED.find(x=>x.name===LAW):null; if(LAW&&!row)throw new Error('no law '+LAW); if(row)row.set(VAL);
  const live=()=>{ let a=0; for(let i=0;i<N;i++) if(palive[i])a++; return a; };
  console.log(JSON.stringify({restored:n,carriedTrialReverted:carried,law:LAW||null,val:row?row.get():null,lawmut:__LAWMUT,bec:BIRTH_ENERGY_COST,met:MET_RENT,metMoved:metMoved()}));
  for(let t=0;t<=T;t++){ if(t%E===0) console.log(JSON.stringify({t,alive:live(),births:__cumBirths|0,dP:__cumDP|0,dA:__cumDA|0,dE:deathsByEscape|0,prey:__preyN|0,law:row?+row.get().toPrecision(4):null,metMoved:metMoved()?1:0,trial:__lawTrial?1:0,errs}));
    globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.log(String(e&&e.stack||e).slice(0,300)); } } };`,'/tmp/rp2.js');
globalThis.__T(r.p,r.g,+(process.env.TICKS||4000),+(process.env.EVERY||100),process.env.LAW||'',+(process.env.VAL||0)); process.exit(0);
