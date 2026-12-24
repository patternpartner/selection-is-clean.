// #691: HOW LONG IS A GENERATION? Continues a saved universe TICKS ticks under INDEX and prints births a tick, the parent's age at birth, living, income and time. X=save INDEX=engine
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'), E=process.env;
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const R0=JSON.parse(fs.readFileSync(E.X,'utf8')), store={selection_genome:R0.g,selection_pop:R0.p}; globalThis.localStorage={getItem:k=>k in store?store[k]:null,setItem(){},removeItem(){},key:()=>null,length:0};
let c=fs.readFileSync(E.INDEX||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const rep=(a,b,n0=1)=>{ const n=c.split(a).length-1; if(n!==n0)throw new Error('site '+n+' '+a.slice(0,60)); c=c.split(a).join(b); };
globalThis.__GT={g:null,pay:null,req:null}; globalThis.__GN={on:false,b:0,age:0,pay:0,n:0};
rep("function taskBirth(i){ const o=i*4;","function taskBirth(i){ const o=i*4; if(globalThis.__GT.g!==null)globalThis.__GT.g[i]=-1;");
rep("function taskMove(w,r){ const a=w*4, b=r*4;","function taskMove(w,r){ const a=w*4, b=r*4; if(globalThis.__GT.g!==null)globalThis.__GT.g[w]=globalThis.__GT.g[r];");
rep("if(REPL_RANK)rPay(P,g);","if(REPL_RANK)rPay(P,g);{ const Q=globalThis.__GT; if(Q.g!==null&&Q.g[P]>=0)Q.pay[Q.g[P]]+=g; }",3);
rep("if(REPL_RANK)replReq.push(i);","if(REPL_RANK){ const Q=globalThis.__GT; if(Q.g!==null&&Q.req!==null&&Q.g[i]>=0)Q.req[Q.g[i]]++; replReq.push(i); }");
rep("function addParticle(x,y,tv,born,parentA,parentB){","function addParticle(x,y,tv,born,parentA,parentB){ if(globalThis.__GN.on&&parentA!==undefined&&parentA>=0)globalThis.__GN.pa=page[parentA]; else globalThis.__GN.pa=-1;");
rep("function taskBirth(i){","function taskBirth(i){ { const Q=globalThis.__GN; if(Q.on&&Q.pa>=0){ Q.b++; Q.age+=Q.pa; } }");
c=c.split("if(REPL_RANK)rPay(P,g);").join("if(REPL_RANK)rPay(P,g); globalThis.__GN.pay+=g; globalThis.__GN.n++;");
const M=require('module'), m=new M('/tmp/mutants-sim.js'); m.filename='/tmp/mutants-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(c+`
;globalThis.__R=function(T){ let al=0,mn=1e9; const w=(k)=>{ for(let t=0;t<k;t++){ globalThis.__detMs+=5; loop(); let a=0; for(let i=0;i<N;i++) if(palive[i])a++; al+=a; if(a<mn)mn=a; } }; w(300); al=0; mn=1e9; const Q=globalThis.__GN, z0=tEv.zN|0, q0=tEv.zQ|0, s0=tEv.steps; Q.on=true; Q.b=Q.age=Q.pay=Q.n=0; const t0=Date.now(); w(T);
 return {alive:al/T,min:mn,birthsPerTick:Q.b/T,parentAge:Q.age/Q.b,incomePerCT:Q.pay/al,paidPerCT:Q.n/al,newPerTick:((tEv.zN|0)-z0)/T,deepPerTick:((tEv.zQ|0)-q0)/T,stepsPerCT:(tEv.steps-s0)/al,msPerTick:(Date.now()-t0)/T}; };`,'/tmp/gen-sim.js');
const r=globalThis.__R(+E.TICKS||600); for(const k in r)r[k]=+r[k].toFixed(3); console.log(JSON.stringify({arm:path.basename(E.INDEX,'.html'),save:path.basename(E.X,'.json'),...r}));
