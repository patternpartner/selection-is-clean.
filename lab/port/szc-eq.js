const fs=require('fs'), path=require('path'); const ROOT=require('path').join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/szc.js'); m.filename='/tmp/szc.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(){ for(let t=0;t<+process.env.TICKS;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} }
 let n=0,bad=0,capped=0; const save=new Uint32Array(oF.length); save.set(oF);
 const test=()=>{ for(const mm of [tNin, tNin-1, 6, 5]){ if(mm<5)continue; const a=mm===5?taskSz5(oF[0]>>>0):Math.max(1,Math.min(255,oSz(0,mm,false))), b=mm===5?a:Math.max(1,oSzC(0,mm,false,255)); n++; if(a!==b)bad++; if(a===255)capped++; } };
 const W=oWD; for(let c=0;c<tG.length;c++){ if(tG[c]===0)continue; for(let x=0;x<W;x++)oF[x]=oG[c*OWM+x]; test(); }
 let sd=12345; const rnd=()=>{ sd=(Math.imul(sd,1103515245)+12345)>>>0; return sd; };
 for(let r=0;r<20000;r++){ const k=rnd()%8; for(let x=0;x<W;x++){ const v=rnd(); oF[x]= k===0?v : k===1?(v&rnd()&rnd()) : k===2?((x&1)?oF[x-1]:v) : k===3?(x<2?v:oF[x&1]) : k===4?(x>=(W>>1)?0xFFFFFFFF:v) : k===5?(x<(W>>1)?0xFFFFFFFF:v) : k===6?((x&2)?0xFFFFFFFF:v) : ((x&2)?0:v); } test(); }
 oF.set(save); return {tNin,W,n,bad,capped}; };`, m.filename);
console.log(JSON.stringify(globalThis.__T()));
