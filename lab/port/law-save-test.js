// #528: a law on probation survives a reload; a law never judged does not. Node, one process: run seed 2 to tick 6,000 (BIRTH_ENERGY_COST
// on probation since 5,707), save, scramble the law state, load, and check. Then the repair: a saved BIRTH_ENERGY_COST of 1.382 with no
// kept verdict returns to 0.25; with a kept verdict it stays.   TASKS=1 TASK_N0=12 MIND=20 SEED=2 node lab/port/law-save-test.js
const fs=require('fs'),path=require('path');const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module');const m=new Module('/tmp/lst.js');m.filename='/tmp/lst.js';m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`;(function(){ let fails=0; const ok=(name,c,info)=>{ console.log((c?'ok    ':'FAIL  ')+name+'   '+(info||'')); if(!c)fails++; };
 const T=+(process.env.T||6000); for(let t=1;t<=T;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} }
 const tr=__lawTrial, name=tr&&LAW_DECLARED[tr.idx]?LAW_DECLARED[tr.idx].name:null;
 ok('a law is on probation at tick '+T, !!tr&&tr.mech===undefined, name+' '+(tr&&tr.from)+' -> '+(tr&&tr.to));
 const enc=encodeGenome(), g=JSON.parse(__b64dec(enc)); ok('the save holds the trial', g.LAWT&&g.LAWT.law===name, JSON.stringify(g.LAWT));
 const row=LAW_DECLARED[tr.idx], snap={from:tr.from,to:tr.to,el:tick-tr.startTick,base:tr.baseline,sum:tr.sum,n:tr.n};
 __lawTrial=null; row.set(tr.from); decodeGenome(enc);
 ok('after a load the trial is back', !!__lawTrial&&LAW_DECLARED[__lawTrial.idx].name===name&&__lawTrial.from===snap.from&&__lawTrial.to===snap.to&&__lawTrial.baseline===snap.base&&__lawTrial.n===snap.n&&(tick-__lawTrial.startTick)===snap.el, 'elapsed '+(__lawTrial?tick-__lawTrial.startTick:'none')+' of '+snap.el);
 ok('and the law holds its proposed value (LAWV keeps 7 figures)', Math.abs(+row.get()-snap.to)<1e-6*Math.max(1,Math.abs(snap.to)), +row.get());
 const b=JSON.parse(__b64dec(enc)); delete b.LAWT; b.LAW=[]; b.LAWV=Object.assign({},b.LAWV,{BIRTH_ENERGY_COST:1.382}); __lawTrial=null;
 decodeGenome(__b64enc(JSON.stringify(b))); ok('a birth cost saved at 1.382 with no kept verdict returns to its default', BIRTH_ENERGY_COST===0.25, BIRTH_ENERGY_COST);
 b.LAW=[[100,'BIRTH_ENERGY_COST',0.25,1.382,1]]; decodeGenome(__b64enc(JSON.stringify(b))); ok('with a kept verdict it stays', Math.abs(BIRTH_ENERGY_COST-1.382)<1e-9, BIRTH_ENERGY_COST);
 console.log(fails?fails+' FAILED':'all 6 ok'); })();`,'/tmp/lst.js');
