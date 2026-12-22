// #603b: the budgeted grade (oSzB) against the reference (oSz) under node. Words are built recursively so that halves are constant 0,
// constant 1, random, a copy of the sibling or its complement at every level (the branches a random word never reaches), at widths 6-12,
// at caps from 1 to 255; then every ground word of a running 12-input world. min(cap, oSzB) must equal min(cap, oSz) everywhere.
//   SEED=11 TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=300 node lab/port/szb-test.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
const code=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module=require('module'); const m=new Module('/tmp/szb-test.js'); m.filename='/tmp/szb-test.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(){ for(let t=0;t<+(process.env.TICKS||300);t++){ globalThis.__detMs+=5; try{loop();}catch(e){} }
  const save=new Uint32Array(oF.length); save.set(oF); let n=0, bad=0, ex=[]; let sd=987654321; const rnd=()=>{ sd=(Math.imul(sd,1103515245)+12345)>>>0; return sd; };
  const caps=process.env.CAPS?process.env.CAPS.split(",").map(Number):[1,2,3,4,5,6,8,13,30,64,100,254,255];   /* #627: CAPS=511,1023,4095 checks larger budgets */
  const cmp=(mm)=>{ for(const c of caps){ for(const ng of [false,true]){ const a=oSz(0,mm,ng), b=oSzB(0,mm,ng,c); const ra=a<0?a:Math.min(c,a), rb=b<0?b:Math.min(c,b); n++; if(ra!==rb){ bad++; if(ex.length<5)ex.push([mm,c,ng,a,b]); } } } };
  const build=(off,w)=>{ if(w===1){ const k=rnd()%5; oF[off]= k===0?0 : k===1?0xFFFFFFFF : k===2?(rnd()&rnd()) : rnd(); return; }
    const h=w>>1; build(off,h); const k=rnd()%6;
    if(k===0)for(let x=0;x<h;x++)oF[off+h+x]=0; else if(k===1)for(let x=0;x<h;x++)oF[off+h+x]=0xFFFFFFFF; else if(k===2)for(let x=0;x<h;x++)oF[off+h+x]=oF[off+x];
    else if(k===3)for(let x=0;x<h;x++)oF[off+h+x]=~oF[off+x]; else build(off+h,h);
    if(rnd()%7===0){ const t=rnd()%2?0:0xFFFFFFFF; for(let x=0;x<h;x++)oF[off+x]=t; } };
  for(let r=0;r<40000;r++){ const mm=6+(r%7); const w=1<<(mm-5); build(0,w); cmp(mm); }
  let g=0; for(let c=0;c<tG.length;c++){ if(tG[c]===0)continue; g++; for(let x=0;x<oWD;x++)oF[x]=oG[c*OWM+x]; cmp(tNin); }
  oF.set(save); return {n,bad,ex,ground:g,tNin}; };`, m.filename);
console.log(JSON.stringify(globalThis.__T()));
