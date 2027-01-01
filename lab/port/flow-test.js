// #791: a tick cut up between creatures is the tick that was never cut. Two worlds of one seed under node: one runs loop() whole, the other is
// stopped after every eighth creature's program, sometimes finished from outside half way (loopFinish, as a message does). Positions, stores,
// ground and the next random draw must agree at every 100th tick.   TASKS=1 TASK_N0=8 TASK_NMAX=8 [TICKS=600] [INDEX=engine] node lab/port/flow-test.js
const {spawnSync}=require('child_process'), fs=require('fs'), path=require('path'), os=require('os'); const ROOT=path.join(__dirname,'..','..');
const src=fs.readFileSync(process.env.INDEX||path.join(ROOT,'engine.html'),'utf8'); const a='function loop(){ if(__tickG!==null)'; if(src.split(a).length!==2){ console.error('FAIL no cut loop in this engine'); process.exit(1); }
const end=src.lastIndexOf('</script>'), cut=src.slice(0,end)+`
;let __cuts=0,__fins=0; flowWanted=function(){ return !__sliceOff; }; flowDraw=function(){ __cuts++; flowGap=-1; }; flowGap=-1; const __realST=setTimeout; const __L=loop;
loop=function(){ if(__tickG!==null){ loopFinish(); return; } const g=loopG(); if(g.next().done)return; __tickG=g; let n=0; while(__tickG!==null){ if(tick%7===0&&++n>20){ __fins++; loopFinish(); } else __tickStep(); } if(tick%500===0)process.stderr.write('cuts '+__cuts+' finished from outside '+__fins+String.fromCharCode(10)); };
`+src.slice(end);
const f=path.join(os.tmpdir(),'flow-cut-'+process.pid+'.html'); fs.writeFileSync(f,cut); const env={...process.env,TICKS:process.env.TICKS||'600'}; let bad=0;
const run=i=>{ const r=spawnSync('node',[path.join(__dirname,'digest.js')],{env:{...env,...i},encoding:'utf8',maxBuffer:1e9}); const m=(r.stdout||'').match(/"digest":"(\w+)","?.*?"alive":(\d+)/); return {d:m?m[1]:'none',c:(r.stderr.match(/cuts .*/g)||[]).pop()||''}; };
for(const s of (process.env.SEEDS||'11,12').split(',')){ const w=run({SEED:s,INDEX:process.env.INDEX||path.join(ROOT,'engine.html')}), c=run({SEED:s,INDEX:f}); const ok=w.d===c.d&&w.d!=='none'&&/cuts [1-9]/.test(c.c); if(!ok)bad++; console.log((ok?'ok   ':'FAIL ')+'seed '+s+' whole '+w.d+' cut '+c.d+' ('+c.c+')'); }
fs.unlinkSync(f); console.log(bad?bad+' failed':'all ok'); process.exit(bad?1:0);
