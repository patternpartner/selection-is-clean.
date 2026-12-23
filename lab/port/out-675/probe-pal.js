// How long does a creature keep the same nearest neighbour in a sector? Read-only: at tick T, ask all 8 sectors of every creature; ask
// again dt ticks later (within one compaction period, so slots hold). Draws nothing.
const fs=require('fs'), path=require('path'); const ROOT='/home/user/selection-is-clean.';
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
let code=fs.readFileSync(ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const M=require('module'), m=new M('/tmp/pal-sim.js'); m.filename='/tmp/pal-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__R=function(){ const out=[]; for(let t=1;t<=1800;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} if(t%450!==2)continue; /* just after a compaction at t%45===0 */
  const A=new Int32Array(N*8).fill(-1), X=px.slice(0,N), Y=py.slice(0,N), al=palive.slice(0,N); const ask=B=>{ for(let i=0;i<N;i++) if(palive[i]) for(let s=0;s<8;s++)B[i*8+s]=taskNeighbour(i,s); }; ask(A);
  let t0=t; const row={t,alive:0,asked:0,hit:0}; for(let i=0;i<N;i++)if(palive[i])row.alive++; for(let q=0;q<N*8;q++){ row.asked+=al[q>>3]?1:0; if(A[q]>=0)row.hit++; }
  for(const dt of [1,5,20,40]){ while(t<t0+dt){ t++; globalThis.__detMs+=5; try{loop();}catch(e){} } const B=new Int32Array(N*8).fill(-1); ask(B); let same=0, n=0, d=0, dn=0, near=0; for(let i=0;i<N;i++){ if(!al[i]||!palive[i])continue; const dx=px[i]-X[i], dy=py[i]-Y[i], dd=Math.hypot(dx,dy); if(dd<200){ d+=dd; dn++; }
      for(let s=0;s<8;s++){ const a=A[i*8+s]; if(a<0||!palive[a])continue; n++; if(B[i*8+s]===a)same++; const ex=px[a]-px[i], ey=py[a]-py[i]; if(ex*ex+ey*ey<4*CELL*CELL)near++; } } row['same'+dt]=+(same/n).toFixed(3); row['stillNear'+dt]=+(near/n).toFixed(3); row['moved'+dt]=+(d/dn).toFixed(1); }
  row.CELL=CELL; out.push(row); console.log(JSON.stringify(row)); } };
`,'/tmp/pal-sim.js'); globalThis.__R();
