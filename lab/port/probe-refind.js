// #634: HOW MUCH OF "NEW" IS A RE-FIND? A universe counts a function as new (tSeenN, the S of every field result) when it is absent
// from the lifetime set, and that set is BOUNDED (TASK_SEENMAX, two generations, #503): a function unpaid for about two generations is
// forgotten and, if paid again, counted as new again. #601f measured this for establishment only. This wraps seen5Add (the one gate every
// count goes through) and checks every key the engine counts as new against an unbounded shadow: a 2^32-bit map of every key ever counted
// (512 MB). Draws nothing; the world is untouched (the digest is printed to show it).
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=3000 EVERY=250 node lab/port/probe-refind.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis);
require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/probe-refind-sim.js'); m.filename='/tmp/probe-refind-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks,every){ let errs=0; const bits=new Uint8Array(1<<29); let nNew=0, nRe=0, wNew=0, wRe=0, s0=tSeenN, rot=0;
  const _add=seen5Add; seen5Add=function(F){ const r=_add(F); if(r){ const k=F>>>0, b=k>>>3, msk=1<<(k&7); nNew++; wNew++; if(bits[b]&msk){ nRe++; wRe++; } else bits[b]|=msk; } return r; };
  const _rot=seen5Rotate; seen5Rotate=function(){ rot++; return _rot(); };
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(tick%every===0){ console.log(JSON.stringify({t:tick,n:tNin,alive:N,seenDelta:tSeenN-s0,counted:nNew,refound:nRe,refoundFrac:+(nRe/Math.max(1,nNew)).toFixed(4),
      win:wNew,winRe:wRe,winFrac:+(wRe/Math.max(1,wNew)).toFixed(4),rotations:rot,errs})); wNew=0; wRe=0; } } };`, '/tmp/probe-refind-sim.js');
globalThis.__P(parseInt(process.env.TICKS||'3000',10), parseInt(process.env.EVERY||'250',10));
