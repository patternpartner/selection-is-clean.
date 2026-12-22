// #622: in a 12-input world, how do outputs per creature-tick grow? Per window: OUTPUT ops carried per program, OUTPUTs executed per
// creature-tick (taskOpN calls with t=4), the loop factor (executed / carried), the share of creatures at the step cap's reach
// (executing >= 1.9x what they carry), and new functions. Read-only: wraps taskOpN with a counter and draws nothing.
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/lp-sim.js'); m.filename='/tmp/lp-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;{ const _t=taskOpN; globalThis.__oc=new Float64Array(1<<17); taskOpN=function(t,s,d,i){ if(t===4)globalThis.__oc[i]++; return _t(t,s,d,i); }; }
globalThis.__M=function(ticks,win){ let s0=tSeenN; for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; loop(); if(t%win===0){ let al=0,L=0,O=0,X=0,cap=0,hiO=0; const hist=[0,0,0,0,0,0,0,0];
   for(let i=0;i<N;i++){ if(!palive[i])continue; al++; const p=pProg[i]||[]; L+=p.length; let o=0; for(const ins of p) if(ins[0]===TASK_OP0+4)o++; O+=o; X+=globalThis.__oc[i]; hist[Math.min(7,o)]++; }
   console.log(JSON.stringify({t,alive:al,len:+(L/al).toFixed(2),outOps:+(O/al).toFixed(2),outExecPerCT:+(X/al/win).toFixed(2),hist,newFns:tSeenN-s0})); s0=tSeenN; globalThis.__oc.fill(0); } } };`, m.filename);
globalThis.__M(+process.env.TICKS||6000, +process.env.WIN||500);
