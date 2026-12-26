// #818 / #717 amendment (measuring session): CHANCE-HELD, and list-free without grade <= 2.   node chance.js save.json ...   (K=5, SEED=717 by default)
// HELD is read.js's: distinct outputs of a creature's circuit that are on its own region's ask list.
// CHANCE-HELD: for each creature, K random circuits of the creature's OWN length, every instruction drawn as the engine's aIns()
// draws a new one (op 0-4, three 4-bit fields), evaluated as askEval/read.js evaluate (registers start at zero), counted on the SAME
// region's list; mean over K. Its own seeded generator, outside any world. HELD-CHANCE = held minus chance-held (mean a creature).
// PER INSTRUCTION: held / mean circuit length. LISTFREE>2: read-guard.js's list-free count (functions OUTPUT by at least 2.5% of the
// living, constants and bare inputs left out) with functions of grade <= 2 left out too, and their grade sum.
const fs=require('fs'), path=require('path'), {sz5}=require(path.join(__dirname,'..','..','sz5.js')); const U=(s,C)=>{ const b=Buffer.from(s,'base64'), a=new Uint8Array(b.length); a.set(b); return new C(a.buffer); };
const IN=[]; for(let v=0;v<8;v++){ const w=new Uint32Array(8); for(let x=0;x<8;x++)w[x]=v<5?[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]:((x>>(v-5))&1?0xFFFFFFFF:0); IN.push(w); }
const sz=(w,m,g)=>{ if(m===5){ const x=(g?~w[0]:w[0])>>>0; return x===0?-1:x===0xFFFFFFFF?-2:sz5(x); } const h=1<<(m-6), lo=w.slice(0,h), hi=w.slice(h); if(lo.join()===hi.join())return sz(lo,m-1,g); const a=sz(lo,m-1,g), b=sz(hi,m-1,g);
  if(a<0&&b<0)return a===-1?0:1; if(a===-1)return b+4; if(b===-1)return a+5; if(a===-2)return 1+sz(hi,m-1,!g); if(b===-2)return 2+sz(lo,m-1,!g); return a+b+4; }, grade=w=>Math.min(sz(w,8,false),sz(w,8,true));
const GC=new Map(), gr=(k,w)=>{ let z=GC.get(k); if(z===undefined)GC.set(k,z=grade(w)); return z; };
const K=+(process.env.K||5); let h=(+(process.env.SEED||717))>>>0; const rnd=()=>{ h=(h+0x6D2B79F5)>>>0; let t=h; t=Math.imul(t^(t>>>15),t|1); t^=t+Math.imul(t^(t>>>7),t|61); return ((t^(t>>>14))>>>0)/4294967296; };
const aIns=()=>((rnd()*5)|0)|(((rnd()*16)|0)<<4)|(((rnd()*16)|0)<<8)|(((rnd()*16)|0)<<12);
const run=p=>{ const r=[0,1,2,3].map(()=>new Uint32Array(8)), o=new Map(); for(const x of p){ const op=x&15,d=(x>>4)&3,s=(x>>8)&3,t=(x>>12)&3; if(op===1)r[d]=r[s].map((v,q)=>~(v&r[t][q])); else if(op===0)r[d]=IN[(x>>8)&7]; else if(op===2)r[d]=r[s]; else if(op===3)o.set(r[d].join(),r[d].slice()); } return o; };
const BARE=new Set([...IN.map(w=>w.join()), new Uint32Array(8).join(), new Uint32Array(8).fill(0xFFFFFFFF).join()]);
for(const f of process.argv.slice(2)){ const P=JSON.parse(JSON.parse(fs.readFileSync(f)).p), A=P.world.ask; if(!A){ console.log(f,'no asks saved'); continue; }
  const RG=A.v===2?4:1, M=A.on.length/RG, W=U(A.w,Uint32Array), T=A.t.map(b=>A.hx===1?Uint16Array.from(b.match(/.{4}/g)||[],x=>parseInt(x,16)):U(b,Uint16Array)), n=P.rows.length, at=[];
  for(let g=0;g<RG;g++){ at.push(new Set()); for(let k=0;k<M;k++) if(A.on[g*M+k])at[g].add(W.slice((g*M+k)*8,(g*M+k)*8+8).join()); }
  const puts=T.map(run); let H=0, C=0, L=0; const cnt=new Map(), wv=new Map();
  for(const R of P.rows){ const g=RG>1?(R[20]|0)&3:0, p=T[R[18]], o=puts[R[18]]; L+=p.length;
    for(const [k,w] of o){ if(at[g].has(k))H++; cnt.set(k,(cnt.get(k)||0)+1); if(!wv.has(k))wv.set(k,w); }
    for(let j=0;j<K;j++){ const q=new Uint16Array(p.length); for(let i=0;i<q.length;i++)q[i]=aIns(); for(const k of run(q).keys()) if(at[g].has(k))C++; } }
  let lf=0, lfz=0, lf2=0, lf2z=0; for(const [k,v] of cnt) if(v>=0.025*n&&!BARE.has(k)){ const z=Math.max(0,gr(k,wv.get(k))); lf++; lfz+=z; if(z>2){ lf2++; lf2z+=z; } }
  let cap=0; for(const R of P.rows) if(T[R[18]].length>=+(process.env.NEAR||1900))cap++; const held=H/n, ch=C/n/K, len=L/n;
  console.log(f.split('/').pop().replace('.json','').padEnd(18),'creatures',n,'| held',held.toFixed(2),'chance-held',ch.toFixed(2),'HELD-CHANCE',(held-ch).toFixed(2),'| length',len.toFixed(1),'near cap',(100*cap/n).toFixed(2)+'%','held/100 instr',(100*held/len).toFixed(2),'| LISTFREE',lf,'grade',lfz,'LISTFREE>2',lf2,'grade',lf2z);
}
