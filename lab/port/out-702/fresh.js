// #702: is a late establishment FRESH?   SAVE=universe.json INDEX=x-B.html TICKS=5000 node lab/port/out-702/fresh.js
// Runs one saved universe on, and keeps an unbounded record of one function in 64 (by its key): when each was first paid since the load, and which have established. An establishment is
// REFOUND if its function had been paid in an earlier window than its slot's birth (the bounded lifetime set forgot it), AGAIN if the same function established before in this run, else FRESH.
// What was paid before the load is unknown to it, so read the later windows. Draws nothing.
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'); require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const r=JSON.parse(fs.readFileSync(process.env.SAVE,'utf8')); globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:k==='selection_pop'?r.p:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/fresh.js'); m.filename='/tmp/fresh.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__P=function(ticks){ let errs=0; const first=new Map(), done=new Set(), W=()=>Math.floor((tick+estBase)/1000); const S=k=>(Math.imul((typeof k==='number'?k:Number(k&0xFFFFFFFFn))|0,0x9E3779B1)>>>26)===0;
  __taskOnPay=function(i,T,kD){ const k=tKey[T]; if(S(k)&&!first.has(k))first.set(k,W()); };
  const neg=new Set(); for(let n=0;n<tSlotN;n++) if(tBW[tSlots[n]*12]<0)neg.add(tKey[tSlots[n]]);   /* established before the load */
  let al=0; for(let i=0;i<N;i++)al+=palive[i]?1:0; console.log(JSON.stringify({start:tick,alive:al,inputs:tNin,boot:__popBoot&&__popBoot.restored,established:neg.size})); let w=W(), e0=tEv.est|0, d0=tEv.estD|0;
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,400)); }
    if(W()!==w){ w=W(); const c={fresh:0,refound:0,again:0,freshD:0,refoundD:0,againD:0};
      for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tBW[T*12]>=0)continue; const k=tKey[T]; if(neg.has(k))continue; neg.add(k); if(!S(k))continue; const D=TASK_SZ[T*48]>8, f=first.get(k), q=done.has(k)?'again':(f!==undefined&&f<-tBW[T*12]-1)?'refound':'fresh'; done.add(k); c[q]++; if(D)c[q+'D']++; }
      for(const k of [...neg]){ /* a dropped slot can establish again */ } const live=new Set(); for(let n=0;n<tSlotN;n++) if(tBW[tSlots[n]*12]<0)live.add(tKey[tSlots[n]]); for(const k of neg) if(!live.has(k))neg.delete(k);
      console.log(JSON.stringify(Object.assign({t,est:(tEv.est|0)-e0,estD:(tEv.estD|0)-d0},c,{sample:first.size,errs}))); e0=tEv.est|0; d0=tEv.estD|0; } } };`,'/tmp/fresh.js');
globalThis.__P(+(process.env.TICKS||5000)); process.exit(0);
