// #708: is the framed drawing invisible to the world?  F=save.json INDEX=x.html DRAW=0|1|2 (0 never drawn, 1 the old picture, 2 the framed one, every 4 ticks) TICKS=60 TASKS=1 TASK_N0=8 TASK_NMAX=8 node lab/port/out-708/exact.js   -> hash of the world after TICKS
const fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..','..','..'); const H=require(path.join(ROOT,'harness-env.js')); H.applyKnobs(globalThis); H(globalThis); const r=JSON.parse(fs.readFileSync(process.env.F,'utf8')); globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:null,setItem(){},removeItem(){},key:()=>null,length:0};
globalThis.__VIEW_FIT=+process.env.DRAW===2?1:0; const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/ex.js'); m.filename='/tmp/ex.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__E=function(p,g,T,D){ __popGenomeStr=g; const n=decodePopulation(p); let errs=0, drawn=0, zmax=1, bad=0, rnd=0;
  const any=()=>new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k==='width'||k==='height'?64:k==='data'?new Uint8ClampedArray(FIELD_W*FIELD_H*4):any(),apply:()=>any(),construct:()=>any(),set:()=>true});
  const HS=a=>{ let h=2166136261; const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength); for(let i=0;i<u.length;i++){ h^=u[i]; h=Math.imul(h,16777619); } return h>>>0; };
  const st=()=>[px,py,vx,vy,amp,pE,pSz,flashX1,flashY1,flashX2,flashY2,tRx,tRy].map(HS).join(',');
  const world=()=>st()+','+HS(grid)+','+HS(pnext)+','+N;
  for(let t=0;t<T;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<2)console.error(String(e&&e.stack||e).slice(0,300)); }
    if(D&&t%4===0){ const a=st(), R=Math.random; let c=0; Math.random=()=>{ c++; return 0.5; }; if(!__artS)__artS=__artInit(); try{ renderArt(); drawn++; }catch(e){ if(errs++<4)console.error('draw',String(e&&e.stack||e).slice(0,400)); } Math.random=R; rnd+=c; if(a.split(',').slice(0,7).join()!==st().split(',').slice(0,7).join())bad++; if(__vz>zmax)zmax=__vz; } }
  return {restored:n,drawn,zoom:+zmax.toFixed(1),draws_from_random:rnd,moved:bad,errs,world:HS(new TextEncoder().encode(world())).toString(16)}; };`,'/tmp/ex.js');
console.log(process.env.F.split('/').pop(),'draw',process.env.DRAW,JSON.stringify(globalThis.__E(r.p,r.g,+(process.env.TICKS||60),+process.env.DRAW))); process.exit(0);
