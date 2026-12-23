// #681: THE TIME-SHIFT CONTEST. Half the creatures from save X, half from save Y of the same universe, in HOME's world (its ground, record,
// germline). Every creature carries a tag (0 X, 1 Y) that its children inherit and nothing reads. Prints Y's share over time.
//   X=a.json Y=b.json HOME=X|Y TICKS=1500 SEED=1 node contest.js      SWAPTAG=1: a null, both halves from X, tags at random
const fs=require('fs'), path=require('path'), ROOT=path.join(__dirname,'..','..','..'); const E=process.env;
require(ROOT+'/harness-env.js').applyKnobs(globalThis); require(ROOT+'/harness-env.js')(globalThis);
const rd=f=>{ const r=JSON.parse(fs.readFileSync(f,'utf8')); return {g:r.g,G:JSON.parse(r.g),P:JSON.parse(r.p)}; };
const X=rd(E.X), Y=E.SWAPTAG?X:rd(E.Y), home=E.HOME==='Y'?Y:X; let h=(+E.SEED||1)*2654435761>>>0; const rnd=()=>{ h=Math.imul(h^(h>>>15),2246822519)>>>0; h=Math.imul(h^(h>>>13),3266489917)>>>0; h=(h^(h>>>16))>>>0; return h/4294967296; };
const pick=(n,k)=>{ const a=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=Math.floor(rnd()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a.slice(0,k); };
const half=Math.floor(Math.min(X.P.rows.length,Y.P.rows.length,1700)/2), out={v:1,ticks:home.P.ticks,W:home.P.W,H:home.P.H,DIMS:home.P.DIMS,MEM:home.P.MEM,rows:[],nk:[],genes:[],obj:{},world:home.P.world,run:[]};
out.nk=[...new Set([...X.P.nk,...Y.P.nk])]; const okeys=[...new Set([...Object.keys(X.P.obj),...Object.keys(Y.P.obj),'vmProgram'])]; for(const k of okeys)out.obj[k]={t:[],i:[]}; const tabs={}; const tags=[];
const order=[]; const put=(S,tag,idx)=>{ const at=new Map(S.P.nk.map((k,q)=>[k,q])); for(const r of idx){ const R=S.P.rows[r].slice(); R[0]*=out.W/S.P.W; R[1]*=out.H/S.P.H; R[7]=tag*100000+R[7]; if(R[16]>=0){ out.run.push(S.P.run[R[16]]); R[16]=out.run.length-1; }
    order.push({R,tag,G:out.nk.map(k=>at.has(k)?S.P.genes[r][at.get(k)]:null),o:okeys.map(k=>{ const o=S.P.obj[k], j=o?o.i[r]:-1; return j>=0?o.t[j]:(S.G[k]!==undefined?S.G[k]:null); })}); } };
if(E.SWAPTAG){ const a=pick(X.P.rows.length,2*half); put(X,0,a.slice(0,half)); put(X,1,a.slice(half)); } else { put(X,0,pick(X.P.rows.length,half)); put(Y,1,pick(Y.P.rows.length,half)); }
for(const q of pick(order.length,order.length)){ const c=order[q]; out.rows.push(c.R); out.genes.push(c.G); tags.push(c.tag); okeys.forEach((k,n)=>{ const v=c.o[n]; if(v&&typeof v==='object'){ const s=k+JSON.stringify(v); if(tabs[s]===undefined){ tabs[s]=out.obj[k].t.length; out.obj[k].t.push(v); } out.obj[k].i.push(tabs[s]); } else out.obj[k].i.push(-1); }); }
const popHash=s=>{ let h=0x811c9dc5; for(let i=0;i<s.length;i++){ h^=s.charCodeAt(i); h=Math.imul(h,0x01000193); } return (h>>>0).toString(36)+':'+s.length; }; out.fp=popHash(home.g);
const store={selection_genome:home.g,selection_pop:JSON.stringify(out)}; globalThis.localStorage={getItem:k=>k in store?store[k]:null,setItem(){},removeItem(){},key:()=>null,length:0};
let c=fs.readFileSync(E.INDEX||ROOT+'/engine.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const rep=(a,b)=>{ const n=c.split(a).length-1; if(n!==1)throw new Error('site '+n+' '+a.slice(0,60)); c=c.replace(a,()=>b); };
globalThis.__TAG={t:null,next:-1,births:[0,0,0],pay:[0,0,0]};
rep("function taskBirth(i){ const o=i*4;","function taskBirth(i){ const o=i*4; { const Q=globalThis.__TAG; if(Q.t===null)Q.t=new Uint8Array(CAP).fill(2); Q.t[i]=Q.next<0?2:Q.next; Q.births[Q.t[i]]++; }");
rep("function taskMove(w,r){ const a=w*4, b=r*4;","function taskMove(w,r){ const a=w*4, b=r*4; globalThis.__TAG.t[w]=globalThis.__TAG.t[r];");
const ap="function addParticle(x,y,tv,born,parentA,parentB){"; rep(ap,ap+" { const Q=globalThis.__TAG; if(Q.boot===undefined)Q.next=(parentA!==undefined&&parentA>=0&&Q.t!==null)?Q.t[parentA]:2; else Q.next=Q.boot; }");
rep("const i=addParticle(fin(R[0],0)*sx,fin(R[1],0)*sy,tv,false); if(i<0)break;","globalThis.__TAG.boot=globalThis.__TAGS[r]; const i=addParticle(fin(R[0],0)*sx,fin(R[1],0)*sy,tv,false); globalThis.__TAG.boot=undefined; if(i<0)break;");
globalThis.__TAGS=tags; const M=require('module'), m=new M('/tmp/contest-sim.js'); m.filename='/tmp/contest-sim.js'; m.paths=M._nodeModulePaths('/tmp');
m._compile(c+`
;globalThis.__R=function(T){ const Q=globalThis.__TAG, S=[]; const cnt=()=>{ const n=[0,0,0]; for(let i=0;i<N;i++) if(palive[i])n[Q.t[i]]++; return n; }; const b0=typeof __popBoot!=='undefined'?__popBoot:null; let errs=0; globalThis.__taskOnPayTag=1;
  S.push([0,...cnt()]); Q.births=[0,0,0]; for(let t=1;t<=T;t++){ globalThis.__detMs+=5; try{ loop(); }catch(e){ if(errs++<2)console.error(String(e.stack||e).slice(0,300)); } if(t%250===0)S.push([t,...cnt()]); }
  return {boot:b0&&{restored:b0.restored,why:b0.why},S,births:Q.births,seen:tSeenN,inputs:tNin,errs}; };`,'/tmp/contest-sim.js');
const r=globalThis.__R(+E.TICKS||1500), z=r.S[r.S.length-1]; console.log(JSON.stringify({X:path.basename(E.X),Y:E.SWAPTAG?'null':path.basename(E.Y),home:E.HOME||'X',seed:+E.SEED||1,shareY:+(z[2]/Math.max(1,z[1]+z[2])).toFixed(3),traj:r.S.map(s=>(s[2]/Math.max(1,s[1]+s[2])).toFixed(2)).join(' '),alive:z.slice(1),births:r.births,boot:r.boot,inputs:r.inputs,errs:r.errs}));
