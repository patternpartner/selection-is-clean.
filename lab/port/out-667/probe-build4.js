// #667: IS WHAT IS NEW BUILT FROM WHAT IS KNOWN? For every new function of span >= 6 (at oLog, the one place a function joins the lifetime
// record), split it on its top input and ask whether each half (a function of one input fewer, its own span reduced the engine's way) is
// already in the universe's lifetime record (seen5Has). A world in which new functions increasingly reuse known halves is building; one in
// which halves are new as often as wholes is searching. Reads only; draws nothing (the digest is printed to check that).
// SEED= TICKS= EVERY= [TASKS=1 ...] node lab/port/out-667/probe-build.js
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..','..');
require(path.join(ROOT,'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT,'harness-env.js'))(globalThis);
let code=fs.readFileSync(path.join(ROOT,'engine.html'),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const A="function oLog(k,z,m){"; if(code.split(A).length!==2)throw new Error('oLog marker');
code=code.replace(A,A+" if(globalThis.__BL)__BL(k,m,z); ");
const Module=require('module'); const m=new Module('/tmp/r667d.js'); m.filename='/tmp/r667d.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;(function(){ const W={hD:0,hM:0,hS:0,qn:0,qE:0,qB:0,n:0,lo:0,hi:0,either:0,both:0,deepKnown:0,bothNew:0,uE:0,uB:0}; const SB=+(process.env.SETBITS||27), SM=(1<<SB)-1; const ST=new Uint32Array(1<<SB), ZT=new Uint8Array(1<<SB), MT=new Uint8Array(1<<SB); let SN=0;
  const sHas=k=>{ k=(k>>>0)||1; let h=Math.imul(k,2654435761)>>>(32-SB); while(true){ const v=ST[h]; if(v===0)return 0; if(v===k)return h+1; h=(h+1)&SM; } };
  const sPut=(k,z,mm)=>{ k=(k>>>0)||1; if(SN>ST.length*0.7)return; let h=Math.imul(k,2654435761)>>>(32-SB); while(true){ const v=ST[h]; if(v===k)return; if(v===0){ ST[h]=k; ZT[h]=Math.min(255,z|0); MT[h]=mm; SN++; return; } h=(h+1)&SM; } };
  globalThis.__BS=()=>SN;
  const span=(arr,off,mm)=>{ let w=1<<(mm-5); while(mm>5){ const h=w>>1; let eq=true; for(let x=0;x<h;x++) if(arr[off+x]!==arr[off+x+h]){ eq=false; break; } if(!eq)break; mm--; w=h; } return mm; };
  globalThis.__BL=function(K,MM,Z){ const src=oFLz>=0?oW:oF, off=oFLz>=0?oFLz:0; const mm=span(src,off,tNin); if(mm<6){ sPut(K,Z,mm); return; }
    const h=1<<(mm-6); const m0=span(src,off,mm-1), m1=span(src,off+h,mm-1);
    const k0=oKeyAt(src,off,m0), k1=oKeyAt(src,off+h,m1); const a=seen5Has(k0), b=seen5Has(k1);
    W.n++; if(a)W.lo++; if(b)W.hi++; if(a||b)W.either++; if(a&&b)W.both++; if((a&&m0>=6)||(b&&m1>=6))W.deepKnown++; if(!a&&!b)W.bothNew++; const ua=sHas(k0), ub=sHas(k1); if(ua||ub)W.uE++; if(ua&&ub)W.uB++; if(Z<ZNOISE[mm]/4){ W.qn++; if(ua||ub)W.qE++; if(ua&&ub)W.qB++; for(const u of [ua,ub]){ if(!u)continue; const zz=ZT[u-1], m2=MT[u-1], nz=m2>=5?ZNOISE[m2]:8; if(zz<nz/4)W.hD++; else if(zz<nz/2)W.hM++; else W.hS++; } } sPut(K,Z,mm); };
  globalThis.__BW=W; })();
globalThis.__D=function(ticks){ const EV=+(process.env.EVERY||1000); const W=globalThis.__BW;
  for(let t=1;t<=ticks;t++){ globalThis.__detMs+=5; try{loop();}catch(e){}
    if(t%EV===0){ const o=TASK_OPEN?oExport():{n:5}; console.log(JSON.stringify({t,n:o.n,newSpan6:W.n,eitherKnown:+(W.either/Math.max(1,W.n)).toFixed(3),bothKnown:+(W.both/Math.max(1,W.n)).toFixed(3),deepHalfKnown:+(W.deepKnown/Math.max(1,W.n)).toFixed(3),bothNew:+(W.bothNew/Math.max(1,W.n)).toFixed(3),allEither:+(W.uE/Math.max(1,W.n)).toFixed(3),allBoth:+(W.uB/Math.max(1,W.n)).toFixed(3),setN:globalThis.__BS(),deepN:W.qn,deepEither:+(W.qE/Math.max(1,W.qn)).toFixed(3),deepBoth:+(W.qB/Math.max(1,W.qn)).toFixed(3),deepHalves:[W.hD,W.hM,W.hS]})); for(const k in W)W[k]=0; } }
  const h=require('crypto').createHash('sha256'); const f=new Float64Array(4); for(let i=0;i<N;i++){ if(!palive[i])continue; f[0]=px[i]; f[1]=py[i]; f[2]=pE?pE[i]:0; f[3]=amp[i]; h.update(Buffer.from(f.buffer)); }
  if(typeof tG!=='undefined'&&tG)h.update(Buffer.from(tG.buffer)); f[0]=Math.random(); h.update(Buffer.from(f.buffer)); console.log(JSON.stringify({digest:h.digest('hex').slice(0,8)})); };
`,'/tmp/r667d.js');
globalThis.__D(parseInt(process.env.TICKS||'3000',10));
