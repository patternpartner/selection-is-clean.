// #661: does anything read cluster-VM registers 4/5 (the reflex signal)?  ARM=intact|sever|ifill|sfill|shuf|iplant|splant SEED= TICKS= [TASKS=1] node lab/port/out-661/reflex.js
// sever: the reflex write disabled. ifill/sfill: intact/sever with all registers zeroed after every cluster-VM call (cuts any leakage into
// other code through the shared vmRegs). shuf: each cluster gets ANOTHER cluster's reflex values (same size, wrong owner: read vs use).
// iplant/splant: POSITIVE CONTROL, every cluster program first runs op 9 (field deposit) from register 4 at k=1.
// Counters: cluster-VM calls, instructions reached that read r4/r5 as a source, op 16 reached (reads r4.. implicitly), op 22 reached with
// its second operand on r4/r5, op 7 from r4/r5, and the living population's mean vmGain and clusterReflexWeight.
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
let code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const ARM=process.env.ARM||'intact';
function rep(a,b){ const n=code.split(a).length-1; if(n!==1)throw new Error('patch count '+n+' for '+a.slice(0,60)); code=code.replace(a,b); }
const G="if(crw>0.001&&cl.reflexThreat!==undefined){";
if(ARM==='sever'||ARM==='sfill'||ARM==='splant'||ARM==='splant4') rep(G,"if(false&&crw>0.001&&cl.reflexThreat!==undefined){");
if(ARM==='shuf'){ rep("vmRegs[4]+=cl.reflexThreat*crw;\n    vmRegs[5]+=cl.reflexTrend*crw;","{ const _c2=clusters[(cIdx+7)%clusters.length]||cl; vmRegs[4]+=(_c2.reflexThreat||0)*crw; vmRegs[5]+=(_c2.reflexTrend||0)*crw; }"); }
// instrument the cluster loop (the vmStep call after the cluster mode is set)
const M="__vmMode=VM_CLUS;__vmProg=prog;"; const at=code.indexOf(M); if(at<0||code.indexOf(M,at+1)>=0)throw new Error('cluster mode marker');
const S="ip=vmStep(op,src,dst,k,si,di,i,j,ip);"; const sAt=code.indexOf(S,at); if(sAt<0)throw new Error('cluster vmStep');
code=code.slice(0,at)+"if(globalThis.__TR0)globalThis.__TR0(); "+code.slice(at,sAt)+"if(globalThis.__TR)globalThis.__TR(op,si,di,k,prog,ip,nInst,cl,crw,genome); "+"{ const _R=globalThis.__R; _R.inst++; if(si===4||si===5){ _R.src45++; if(op===7)_R.op7++; } if(op===16)_R.op16++; if(op===22&&((si+1)%__vmRC===4||(si+1)%__vmRC===5))_R.op22++; }"+code.slice(sAt);
if(ARM==='iplant4'||ARM==='splant4'){ const L="for(let ip=0,_cs=0;ip<nInst&&_cs<nInst*2;ip++,_cs++){"; const lAt=code.indexOf(L,at); if(lAt<0)throw new Error('loop'); code=code.slice(0,lAt)+"vmStep(4,4,0,1,4,0,i,j,0); "+code.slice(lAt); }
if(ARM==='iplant'||ARM==='splant'){ const L="for(let ip=0,_cs=0;ip<nInst&&_cs<nInst*2;ip++,_cs++){"; const lAt=code.indexOf(L,at); if(lAt<0)throw new Error('loop'); code=code.slice(0,lAt)+"vmStep(9,4,0,1,4,0,i,j,0); "+code.slice(lAt); }
rep("function executeClusterVM(i,j,sim,d){","function executeClusterVM(i,j,sim,d){ globalThis.__R.calls++; try{ return executeClusterVM_(i,j,sim,d); } finally{ if(globalThis.__RFILL)vmRegs.fill(0); } }\nfunction executeClusterVM_(i,j,sim,d){");
const T={fate:{},ops:{},progs:new Set(),lin:new Set(),zeroSig:0,sigReads:0}; let taint=0, live=[];
// taint: a bitmask of registers carrying the value read from r4/r5 in this call. Fates are per read (the read instruction's own op).
const bump=(o,k)=>{o[k]=(o[k]||0)+1;};
globalThis.__TR0=()=>{ for(const r of live)bump(T.fate,'unused at end'); taint=0; live=[]; };
globalThis.__TR=(op,si,di,k,prog,ip,n,cl,crw,G)=>{ if(!process.env.TRACE)return; const R4=(si===4||si===5);
  if(R4&&op>=237&&op<427){ const b=G&&G.boundOpcodes, sl=op-237, at=b&&sl<b.length?(G.userAtoms&&G.userAtoms[b[sl]]):null; bump(T.ops,op); T.progs.add(JSON.stringify(prog.map(x=>[x[0],x[1],x[2]]))); T.lin.add(cl.lineageID||cl.id); T.sigReads++; if(!(crw>0.001&&(cl.reflexThreat||cl.reflexTrend)))T.zeroSig++; bump(T.fate, at?'bound op: atom ran':'bound op: slot empty, no-op'+(b?' (slots '+b.length+')':' (no slots)')); return; }
  const tin=R4||((taint>>si)&1);
  if(R4){ bump(T.ops,op); T.progs.add(JSON.stringify(prog.map(x=>[x[0],x[1],x[2]]))); T.lin.add(cl.lineageID||cl.id); T.sigReads++; if(!(crw>0.001&&(cl.reflexThreat||cl.reflexTrend)))T.zeroSig++;
    if(op===5||op===6){ bump(T.fate,'not a register read (op '+op+')'); return; } }
  if(!tin){ if(op===0||op===3||op===5||op===6){ if((taint>>di)&1){ taint&=~(1<<di); if(live.length){live.pop(); bump(T.fate,'overwritten');} } } return; }
  if(op===4){ bump(T.fate,k===0?'emitted at k=0':'emitted to an action'); if(R4)return; live.length&&live.pop(); return; }
  if(op===7||op===9||op===11){ bump(T.fate,'written out by op '+op); live.length&&live.pop(); return; }
  if(op===3){ taint|=(1<<di); if(R4)live.push(1); bump(T.ops,'thr'); return; }
  if(op===0||op===1||op===2){ if(op===2&&!((taint>>di)&1)&&false){} taint|=(1<<di); if(R4)live.push(1); return; }
  bump(T.fate,'other op '+op); if(R4)return; };
globalThis.__T=T;
globalThis.__R={calls:0,inst:0,src45:0,op16:0,op22:0,op7:0}; globalThis.__RFILL=(ARM==='ifill'||ARM==='sfill');
const Module=require('module'); const m=new Module('/tmp/r661.js'); m.filename='/tmp/r661.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__D=function(ticks){ for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){} }
  const h=require('crypto').createHash('sha256'); let alive=0,g=0,c=0,ng=0; const f=new Float64Array(4);
  for(let i=0;i<N;i++){ if(!palive[i])continue; alive++; f[0]=px[i]; f[1]=py[i]; f[2]=pE?pE[i]:0; f[3]=amp[i]; h.update(Buffer.from(f.buffer)); const G=pGenome[i]; if(G){ ng++; g+=G.vmGain||1; c+=G.clusterReflexWeight||0; } }
  if(typeof TASKS_ON!=='undefined'&&TASKS_ON&&typeof tG!=='undefined'&&tG)h.update(Buffer.from(tG.buffer)); h.update(Buffer.from(field.buffer.slice(0)));
  f[0]=Math.random(); h.update(Buffer.from(f.buffer));
  return {arm:process.env.ARM||'intact', seed:process.env.SEED, tasks:!!(typeof TASKS_ON!=='undefined'&&TASKS_ON), digest:h.digest('hex').slice(0,8), alive, clusters:clusters.length, R:globalThis.__R, vmGain:+(g/Math.max(1,ng)).toFixed(3), crw:+(c/Math.max(1,ng)).toFixed(3), trace:process.env.TRACE?{fate:globalThis.__T.fate,ops:globalThis.__T.ops,programs:globalThis.__T.progs.size,lineages:globalThis.__T.lin.size,reads:globalThis.__T.sigReads,readsWithZeroSignal:globalThis.__T.zeroSig}:undefined}; };
`,'/tmp/r661.js');
console.log(JSON.stringify(globalThis.__D(parseInt(process.env.TICKS||'3000',10))));
