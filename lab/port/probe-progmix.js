// #619: what changes in the programs when a 12-input world's finds jump (tick ~3,000)? Per window: mean program length, task ops of each
// kind per program (INPUT, NAND, COPY, READ, OUTPUT = TASK_OP0+0..4), outputs and paid per window. Read-only.
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/pm-sim.js'); m.filename='/tmp/pm-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__M=function(ticks,win){ let o0=0,p0=0,s0=tSeenN; for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; loop(); if(t%win===0){ let al=0,L=0; const k=[0,0,0,0,0];
   for(let i=0;i<N;i++){ if(!palive[i])continue; al++; const p=pProg[i]||[]; L+=p.length; for(const ins of p){ const d=ins[0]-TASK_OP0; if(d>=0&&d<5)k[d]++; } }
   console.log(JSON.stringify({t,alive:al,len:+(L/al).toFixed(2),input:+(k[0]/al).toFixed(2),nand:+(k[1]/al).toFixed(2),copy:+(k[2]/al).toFixed(2),read:+(k[3]/al).toFixed(2),output:+(k[4]/al).toFixed(2),outs:tEv.outs-o0,paid:tEv.paid-p0,newFns:tSeenN-s0})); o0=tEv.outs; p0=tEv.paid; s0=tSeenN; } } };`, m.filename);
globalThis.__M(+process.env.TICKS||4000, +process.env.WIN||500);
