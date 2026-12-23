// #678's weak point: does TASK_ZTENT move new functions just under the ruler's line, or make the whole distribution more structured?
// Uncapped grade of every new function (oZ0V, TASK_ZSAMP=1) over its span's coin-flip grade, in 16ths of noise. Node, counters only.
const fs=require('fs'); const ROOT=__dirname+'/../../..'; globalThis.__TASK_ZSAMP=1; require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const T=+process.env.TICKS||1200; globalThis.__H=new Float64Array(20); globalThis.__HS=new Float64Array(13);
let c=fs.readFileSync(ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const a="const zr=m>=5?ZNOISE[m]:1;", n=c.split(a).length-1; if(n!==2)throw new Error('sites '+n);
c=c.split(a).join(a+" if(m>=5){ globalThis.__H[Math.min(19,Math.floor(16*oZ0V/zr))]+=oZ0W; globalThis.__HS[m]+=oZ0W; }");
const M=require('module'), m=new M('/tmp/hist-sim.js'); m.filename='/tmp/hist-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(c+`
;globalThis.__R=function(){ let h0=null; for(let t=1;t<=${T};t++){ globalThis.__detMs+=5; try{loop();}catch(e){} if(t===${T>>1})h0=Array.from(globalThis.__H); } return {h:Array.from(globalThis.__H).map((v,i)=>v-h0[i]),seen:tSeenN,zN:tEv.zN,zQ:tEv.zQ}; };`,'/tmp/hist-sim.js');
const r=globalThis.__R(), tot=r.h.reduce((x,y)=>x+y,0); console.log(JSON.stringify({seed:process.env.SEED,tent:process.env.TASK_ZTENT||'0',seen:r.seen,late:tot,under8th:+((r.h[0]+r.h[1])/tot).toFixed(4),under8thCount:r.h[0]+r.h[1],under4th:+((r.h[0]+r.h[1]+r.h[2]+r.h[3])/tot).toFixed(3),by16ths:r.h.slice(0,9).map(v=>+(v/tot).toFixed(3))}));
