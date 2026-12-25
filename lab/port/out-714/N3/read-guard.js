// #815: two guards on #714's reader, read from the same saves. node read-guard.js save.json ...
// LISTFREE: distinct functions OUTPUT by at least 2.5% of the living, whether or not any ask list holds them, and their grade sum (same grade as read.js); the two constants and the eight bare inputs are left out, as no list can hold them.
// SHUFFLED HOME/AWAY (B saves): read.js's home/away with region labels shuffled among the creatures (populations per region kept), mean of 20 shuffles, seeded; the drift floor for line 4.
const fs=require('fs'), path=require('path'), {sz5}=require(path.join(__dirname,'..','..','sz5.js')); const U=(s,C)=>{ const b=Buffer.from(s,'base64'), a=new Uint8Array(b.length); a.set(b); return new C(a.buffer); };
const IN=[]; for(let v=0;v<8;v++){ const w=new Uint32Array(8); for(let x=0;x<8;x++)w[x]=v<5?[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]:((x>>(v-5))&1?0xFFFFFFFF:0); IN.push(w); }
const sz=(w,m,g)=>{ if(m===5){ const x=(g?~w[0]:w[0])>>>0; return x===0?-1:x===0xFFFFFFFF?-2:sz5(x); } const h=1<<(m-6), lo=w.slice(0,h), hi=w.slice(h); if(lo.join()===hi.join())return sz(lo,m-1,g); const a=sz(lo,m-1,g), b=sz(hi,m-1,g);
  if(a<0&&b<0)return a===-1?0:1; if(a===-1)return b+4; if(b===-1)return a+5; if(a===-2)return 1+sz(hi,m-1,!g); if(b===-2)return 2+sz(lo,m-1,!g); return a+b+4; }, grade=w=>Math.min(sz(w,8,false),sz(w,8,true));
const GC=new Map(), gr=(k,w)=>{ let z=GC.get(k); if(z===undefined)GC.set(k,z=grade(w)); return z; };
let h=12345; const rnd=()=>{ h=Math.imul(h^(h>>>15),2246822519)>>>0; h=Math.imul(h^(h>>>13),3266489917)>>>0; h=(h^(h>>>16))>>>0; return h/4294967296; };
for(const f of process.argv.slice(2)){ const P=JSON.parse(JSON.parse(fs.readFileSync(f)).p), A=P.world.ask; if(!A){ console.log(f,'no asks saved'); continue; }
  const RG=A.v===2?4:1, M=A.on.length/RG, W=U(A.w,Uint32Array), T=A.t.map(b=>A.hx===1?Uint16Array.from(b.match(/.{4}/g)||[],x=>parseInt(x,16)):U(b,Uint16Array)), n=P.rows.length, at=[];
  for(let g=0;g<RG;g++){ at.push(new Set()); for(let k=0;k<M;k++) if(A.on[g*M+k])at[g].add(W.slice((g*M+k)*8,(g*M+k)*8+8).join()); }
  const puts=T.map(p=>{ const r=[0,1,2,3].map(()=>new Uint32Array(8)), o=new Map(); for(const x of p){ const op=x&15,d=(x>>4)&3,s=(x>>8)&3,t=(x>>12)&3; if(op===1)r[d]=r[s].map((v,q)=>~(v&r[t][q])); else if(op===0)r[d]=IN[(x>>8)&7]; else if(op===2)r[d]=r[s]; else if(op===3)o.set(r[d].join(),r[d].slice()); } return o; });
  // list-free: every distinct output function, counted by creatures
  const cnt=new Map(), wv=new Map(); for(const R of P.rows){ for(const [k,w] of puts[R[18]]){ cnt.set(k,(cnt.get(k)||0)+1); if(!wv.has(k))wv.set(k,w); } }
  const BARE=new Set([...IN.map(w=>w.join()), new Uint32Array(8).join(), new Uint32Array(8).fill(0xFFFFFFFF).join()]); let lf=0, lfz=0, triv=0; for(const [k,v] of cnt) if(v>=0.025*n){ if(BARE.has(k)){ triv++; continue; } lf++; lfz+=Math.max(0,gr(k,wv.get(k))); }   /* the two constants and the eight bare inputs are not counted (no ask list can hold them) */
  // home/away, and the same with region labels shuffled
  const rg=P.rows.map(R=>RG>1?(R[20]|0)&3:0), ha=lab=>{ let H=0,aw=0; P.rows.forEach((R,i)=>{ const g=lab[i]; for(const k of puts[R[18]].keys()){ if(at[g].has(k))H++; for(let q=0;q<RG;q++) if(q!==g&&at[q].has(k))aw++; } }); return [H/n, RG>1?aw/n/(RG-1):NaN]; };
  const [H0,A0]=ha(rg); let sh=NaN; if(RG>1){ let s=0; for(let r=0;r<20;r++){ const lab=rg.slice(); for(let i=lab.length-1;i>0;i--){ const j=(rnd()*(i+1))|0; [lab[i],lab[j]]=[lab[j],lab[i]]; } const [h1,a1]=ha(lab); s+=h1/Math.max(1e-9,a1); } sh=s/20; }
  console.log(f.split('/').pop().replace('.json','').padEnd(18),'creatures',n,'| LISTFREE things by 2.5%',lf,'grade',lfz,'(trivial',triv+')','| home',H0.toFixed(2),'away',isNaN(A0)?'-':A0.toFixed(2),'home/away',isNaN(A0)?'-':(H0/A0).toFixed(2),'| shuffled home/away',isNaN(sh)?'-':sh.toFixed(2));
}
