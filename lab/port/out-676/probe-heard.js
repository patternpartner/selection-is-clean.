// #676: what was heard before a new function was made? World-identical (counters only, no draws). Each register carries a mask of what went into
// it since its last overwrite: 1 a live creature's word, 2 a ground word, 4 a heard word that was DEEP (its grade under a quarter of a coin
// flip's for its span), 8 a heard word that was not. READ/INPUT/COPY set it, NAND joins. Each new function is tallied by mask and by
// whether it is itself deep. Within one world, so no arm-to-arm noise. Prints one JSON line; the last OUT ticks are the reading.
const fs=require('fs'); const ROOT=__dirname+'/../../..'; require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const T=+process.env.TICKS||1200, FROM=+process.env.FROM||Math.floor(T/2);
globalThis.__pH={m:null,n:new Float64Array(32),k:-1,rd:new Float64Array(8)};
let c=fs.readFileSync(process.env.ENGINE||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1]; let sites=0;
const rep=(a,b)=>{ const n=c.split(a).length-1; if(n!==1)throw new Error('site '+n+' '+a.slice(0,60)); c=c.replace(a,()=>b); sites++; };
rep("function taskOpN(t,src,dst,i){ const d=Math.abs(dst|0)&3, s=Math.abs(src|0)&3, o=i*4, kD=o+d, kS=o+s, D=kD*OWM, S=kS*OWM, e=tEpoch, WD=oWD;",
 "function pHz(k,z){ if(k<0)return 8; const m=oC[k]; return (m>=5&&z<0.25*ZNOISE[m])?4:8; }\nfunction taskOpN(t,src,dst,i){ const d=Math.abs(dst|0)&3, s=Math.abs(src|0)&3, o=i*4, kD=o+d, kS=o+s, D=kD*OWM, S=kS*OWM, e=tEpoch, WD=oWD; const PH=globalThis.__pH; if(PH.m===null){ PH.m=new Uint8Array(CAP*4); PH.w=new Uint8Array(CAP*4); PH.c=new Float64Array(128); } PH.k=kD; if(t===0){ PH.m[kD]=0; PH.w[kD]=0; } else if(t===1){ PH.m[kD]|=PH.m[kS]; if(kS!==kD)PH.w[kD]=Math.min(7,PH.w[kD]+PH.w[kS]); } else if(t===2){ PH.m[kD]=PH.m[kS]; PH.w[kD]=PH.w[kS]; }");
rep("const k=taskFind5(key); tK.fill(-1,kD*4,kD*4+4); if(k>=0)tK[kD*4]=k; const q=o+tRdI[i]; tRd[q]=oHash(oW,D,false); tRdE[q]=e;",
 "const k=taskFind5(key); { const v=2|pHz(k,tGZ[c]); PH.m[kD]=v; PH.w[kD]=1; PH.rd[v&4?1:0]++; } tK.fill(-1,kD*4,kD*4+4); if(k>=0)tK[kD*4]=k; const q=o+tRdI[i]; tRd[q]=oHash(oW,D,false); tRdE[q]=e;");
rep("if(nz)tEv.readHits++;","if(nz)tEv.readHits++; { const k=tLastK[a], v=nz?(1|pHz(k,k>=0?TASK_SZ[k]:0)):0; PH.m[kD]=v; PH.w[kD]=nz?1:0; PH.rd[v&4?3:2]++; }");
rep("function oMove(w,r){","function oMove(w,r){ if(globalThis.__pH.m!==null)for(let q=0;q<4;q++){ globalThis.__pH.m[w*4+q]=globalThis.__pH.m[r*4+q]; globalThis.__pH.w[w*4+q]=globalThis.__pH.w[r*4+q]; }");
rep("function oBirth(i){","function oBirth(i){ if(globalThis.__pH.m!==null){ globalThis.__pH.m.fill(0,i*4,i*4+4); globalThis.__pH.w.fill(0,i*4,i*4+4); }");
rep("function oLog(k,z,m){","function oLog(k,z,m){ { const PH=globalThis.__pH; if(PH.k>=0&&PH.m!==null){ const dp=(m>=5&&z<0.25*ZNOISE[m])?1:0; PH.n[PH.m[PH.k]*2+dp]++; if(tick>=(+process.env.FROM||600))PH.c[PH.w[PH.k]*8+(PH.m[PH.k]>>2)*2+dp]++; } }");
const M=require('module'), m=new M('/tmp/ph-sim.js'); m.filename='/tmp/ph-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(c+`
;globalThis.__R=function(){ let a=null; for(let t=1;t<=${T};t++){ globalThis.__detMs+=5; try{loop();}catch(e){} if(t===${FROM}){ a=[Array.from(globalThis.__pH.n),Array.from(globalThis.__pH.rd)]; } }
 const P=globalThis.__pH; return {n:Array.from(P.n).map((v,i)=>v-a[0][i]),rd:Array.from(P.rd).map((v,i)=>v-a[1][i]),seen:tSeenN,alive:(()=>{let c=0;for(let i=0;i<N;i++)c+=palive[i]?1:0;return c})(),inputs:tNin}; };`,'/tmp/ph-sim.js');
const r=globalThis.__R(); const N=k=>r.n[k*2]+r.n[k*2+1], tot=r.n.reduce((a,b)=>a+b,0), dt=r.n.reduce((a,b,i)=>a+(i&1?b:0),0);
const g=f=>{ let n=0,d=0; for(let k=0;k<16;k++) if(f(k)){ n+=N(k); d+=r.n[k*2+1]; } return {ofNew:+(n/tot).toFixed(3),deepShare:+(d/Math.max(1,n)).toFixed(3),ofDeep:+(d/Math.max(1,dt)).toFixed(3)}; };
console.log(JSON.stringify({seed:process.env.SEED,sites,seen:r.seen,alive:r.alive,inputs:r.inputs,tot,deep:+(dt/tot).toFixed(3),readsDeep:{ground:+(r.rd[1]/(r.rd[0]+r.rd[1])).toFixed(3),live:+(r.rd[3]/(r.rd[2]+r.rd[3])).toFixed(3),groundOfReads:+((r.rd[0]+r.rd[1])/(r.rd[0]+r.rd[1]+r.rd[2]+r.rd[3])).toFixed(3)}}));
for(const [l,f] of [['nothing heard',k=>(k&3)===0],['live only',k=>(k&3)===1],['ground only',k=>(k&3)===2],['both',k=>(k&3)===3],['heard deep only',k=>(k&12)===4],['heard deep + shallow',k=>(k&12)===12],['heard shallow only',k=>(k&12)===8]])console.log('  ',l.padEnd(22),JSON.stringify(g(f)));

// by how many heard words went in (a word joined to itself counted once; 7 = seven or more) and which kind they were
{ const C=globalThis.__pH.c, nm=['none','all deep','all shallow','mixed']; for(let w=1;w<8;w++){ const o=[]; for(let q=1;q<4;q++){ const a=C[w*8+q*2], d=C[w*8+q*2+1]; if(a+d>2000)o.push(nm[q]+' '+(d/(a+d)).toFixed(2)+' (n '+((a+d)/tot).toFixed(3)+')'); } console.log('   words '+w+(w===7?'+':' '),o.join('   ')); } }
