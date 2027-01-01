// #601c: establishment tracking survives a reload. Process 1 runs a 12-input world to S, saves, and writes the tracked functions it saved
// (key, m, birth window, this window's count). Process 2 boots fresh (tick 0), loads that save, re-creates each saved function's pool the
// way a payment would (oSlot) and checks it comes back tracked with the same birth window, and that estBase carries the absolute tick.
//   node lab/port/est-save-test.js            (SEED 11, 12 inputs, S=2500)
const fs=require('fs'), path=require('path'), {execFileSync}=require('child_process'); const ROOT=path.join(__dirname,'..','..');
const TMP=process.env.TMPF||'/tmp/est-save.json', S=+(process.env.S||2500);
if(process.env.PHASE){
  require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
  const code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
  const Module=require('module'); const m=new Module('/tmp/est-save-sim.js'); m.filename='/tmp/est-save-sim.js'; m.paths=Module._nodeModulePaths('/tmp');
  m._compile(code+`
;globalThis.__run=function(n){ for(let t=1;t<=n;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} } };
globalThis.__p1=function(S,f){ __run(S); const w={}; oSave(w); const L=[]; for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]>0&&tN[T*12]>=EST_SAVEMIN)L.push([tKey[T],oM[T*48],tBW[T*12],tNW[T*24]]); }
  let tracked=0; for(let n=0;n<tSlotN;n++)if(tBW[tSlots[n]*12]>0)tracked++;
  require('fs').writeFileSync(f,JSON.stringify({open:w.open,L,tick,est:tEv.est|0,tracked})); };
globalThis.__p2=function(f){ __run(1); const D=JSON.parse(require('fs').readFileSync(f,'utf8')); const t0=tick; oLoad(D.open);
  const pend=estPend?estPK.length:-1; const w2={}; oSave(w2); const resaved=w2.open.et?atob(w2.open.et).length/12:-1; let ok=0, bad=0, ex=[]; const wNow=Math.floor((tick+estBase)/1000);
  for(const [k,mm,b,nw] of D.L){ const T=oSlot(k>>>0,mm); if(T<0){ bad++; continue; } const nwOk=(wNow===Math.floor(D.open.eb/1000))?nw:0; if(tBW[T*12]===b&&tNW[T*24]===nwOk)ok++; else { bad++; if(ex.length<3)ex.push([k,b,tBW[T*12],nw,tNW[T*24]]); } }
  return {savedTick:D.tick, loadTick:t0, estBase, absOk:estBase+t0===D.tick, savedTracked:D.tracked, saved:D.L.length, pend, restored:ok, bad, ex, pendLeft:estPend?estPB.filter(x=>x>0).length:-1, resaved}; };`, '/tmp/est-save-sim.js');
  if(process.env.PHASE==='1')globalThis.__p1(S,TMP); else console.log(JSON.stringify(globalThis.__p2(TMP)));
} else {
  const env=Object.assign({},process.env,{SEED:process.env.SEED||'11',TASKS:'1',TASK_N0:'12',TASK_NMAX:'12'});
  execFileSync('node',[__filename],{env:Object.assign({},env,{PHASE:'1'}),stdio:'inherit'});
  const r=JSON.parse(execFileSync('node',[__filename],{env:Object.assign({},env,{PHASE:'2'})}).toString().trim().split('\n').pop());
  r.ok=r.absOk&&r.saved>0&&r.bad===0&&r.restored===r.saved&&r.pendLeft===0&&r.pend===r.saved&&r.resaved>=r.saved; console.log(JSON.stringify(r)); process.exit(r.ok?0:1);
}
