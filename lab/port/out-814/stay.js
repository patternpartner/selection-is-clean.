// #814: do creatures stay where they are born?   F=save.json INDEX=engine.html TICKS=2000 node stay.js   (draws nothing)
const fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..','..','..');
const H=require(path.join(ROOT,'harness-env.js')); H.applyKnobs(globalThis); H(globalThis); const NS=require(path.join(ROOT,'novelty-shadows.js'));
const r=JSON.parse(fs.readFileSync(process.env.F,'utf8')); globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/stay.js'); m.filename='/tmp/stay.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__S=function(p,g,T){ __popGenomeStr=g; const n=decodePopulation(p); let errs=0;
  const bx=new Float64Array(CAP).fill(NaN), by=new Float64Array(CAP), bt=new Int32Array(CAP), b2=new Int8Array(CAP), b4=new Int8Array(CAP), left2=new Int8Array(CAP), left4=new Int8Array(CAP), r2p=new Int8Array(CAP).fill(-1), r4p=new Int8Array(CAP).fill(-1);
  // regions fixed from the living at the start
  const xs=[],all=[]; for(let i=0;i<N;i++) if(palive[i]){ xs.push(px[i]); all.push(i); } xs.sort((a,b)=>a-b); const mx=xs[xs.length>>1];
  const yl=[],yr=[]; for(const i of all)(px[i]<mx?yl:yr).push(py[i]); yl.sort((a,b)=>a-b); yr.sort((a,b)=>a-b); const myl=yl[yl.length>>1], myr=yr[yr.length>>1];
  const R2=i=>px[i]<mx?0:1, R4=i=>px[i]<mx?(py[i]<myl?0:1):(py[i]<myr?2:3);
  const ages=[50,100,200,400], dist={50:[],100:[],200:[],400:[]}, par=[]; let dead={n:0,same2:0,same4:0}, long={n:0,left2:0,left4:0}, pay={n:0,in2:0,in4:0}, chg=[];
  (${NS.COMPACT})(function(ni){ for(const a of [bx,by,bt,b2,b4,left2,left4,r2p,r4p]) NS_compactArray(a,ni); });
  const _ap=addParticle; addParticle=function(x,y,tv,born,pa,pb){ const i=_ap.apply(this,arguments); if(i>=0&&pa!==undefined&&pa>=0){ bx[i]=px[i]; by[i]=py[i]; bt[i]=tick; b2[i]=R2(i); b4[i]=R4(i); left2[i]=0; left4[i]=0; r2p[i]=-1; r4p[i]=-1; par.push(Math.hypot(px[i]-px[pa],py[i]-py[pa])/W); } return i; };
  __taskOnPay=function(i,TT,kD){ if(isNaN(bx[i]))return; pay.n++; if(R2(i)===b2[i])pay.in2++; if(R4(i)===b4[i])pay.in4++; };
  const wasAlive=new Uint8Array(CAP); for(let i=0;i<N;i++){ wasAlive[i]=palive[i]; r2p[i]=palive[i]?R2(i):-1; r4p[i]=palive[i]?R4(i):-1; }
  NS_compactArray.wa=wasAlive;
  for(let t=1;t<=T;t++){ globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.error(String(e&&e.stack||e).slice(0,300)); }
    for(let i=0;i<N;i++){ if(isNaN(bx[i]))continue;
      if(!palive[i]){ dead.n++; if(R2(i)===b2[i])dead.same2++; if(R4(i)===b4[i])dead.same4++; bx[i]=NaN; continue; }
      const a=tick-bt[i]; if(R2(i)!==b2[i])left2[i]=1; if(R4(i)!==b4[i])left4[i]=1;
      if(dist[a])dist[a].push(Math.hypot(px[i]-bx[i],py[i]-by[i])/W);
      if(a===400){ long.n++; long.left2+=left2[i]; long.left4+=left4[i]; } }
    if(t%100===0){ let n=0,c2=0,c4=0; for(let i=0;i<N;i++) if(palive[i]){ if(r2p[i]>=0){ n++; if(R2(i)!==r2p[i])c2++; if(R4(i)!==r4p[i])c4++; } } chg.push([t,n?c2/n:0,n?c4/n:0]); for(let i=0;i<N;i++){ r2p[i]=palive[i]?R2(i):-1; r4p[i]=palive[i]?R4(i):-1; } } }
  const q=(a,f)=>{ if(!a.length)return null; const s=a.slice().sort((x,y)=>x-y); return +s[Math.min(s.length-1,Math.floor(f*s.length))].toFixed(4); };
  return {restored:n,W,H,cut:{mx:+mx.toFixed(1),myl:+myl.toFixed(1),myr:+myr.toFixed(1)},dist:Object.fromEntries(ages.map(a=>[a,{n:dist[a].length,med:q(dist[a],.5),p90:q(dist[a],.9)}])),parent:{n:par.length,med:q(par,.5),p90:q(par,.9)},
    deadInBirth:{n:dead.n,halves:+(dead.same2/Math.max(1,dead.n)).toFixed(3),quarters:+(dead.same4/Math.max(1,dead.n)).toFixed(3)},ever400:{n:long.n,leftHalf:+(long.left2/Math.max(1,long.n)).toFixed(3),leftQuarter:+(long.left4/Math.max(1,long.n)).toFixed(3)},
    changePer100:{halves:+(chg.reduce((s,c)=>s+c[1],0)/chg.length).toFixed(3),quarters:+(chg.reduce((s,c)=>s+c[2],0)/chg.length).toFixed(3)},paidInBirth:{n:pay.n,halves:+(pay.in2/Math.max(1,pay.n)).toFixed(3),quarters:+(pay.in4/Math.max(1,pay.n)).toFixed(3)},errs}; };
function NS_compactArray(a,ni){ for(let r=0;r<ni.length;r++){ const w=ni[r]; if(w<0||w===r)continue; a[w]=a[r]; } }`,'/tmp/stay.js');
console.log(JSON.stringify(globalThis.__S(r.p,r.g,+(process.env.TICKS||2000)))); process.exit(0);
