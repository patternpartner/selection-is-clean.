// #820 (measuring session): two controls for #720 that do not depend on the list a world grows.   REF=dir node fixed.js save.json ...
// FIXED-LIST HELD: each creature's circuit scored on the ask lists of the pair's COMMON STARTING SAVE (REF/REFPRE<universe>.json, REFPRE default B-L12-;
// the same file for both arms), region by region, so neither arm's own list (NEAR's asks, 2,048 places against 512) enters. Plus the
// same with chance taken off (K random circuits of the creature's own length, drawn as aIns() draws, one stream per file, SEED 720).
// VARIETY: distinct circuits among the living, and their effective number exp(entropy) of circuit shares; same per region (mean).
const fs=require('fs'), path=require('path'); const U=(s,C)=>{ const b=Buffer.from(s,'base64'), a=new Uint8Array(b.length); a.set(b); return new C(a.buffer); };
const IN=[]; for(let v=0;v<8;v++){ const w=new Uint32Array(8); for(let x=0;x<8;x++)w[x]=v<5?[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]:((x>>(v-5))&1?0xFFFFFFFF:0); IN.push(w); }
const run=p=>{ const r=[0,1,2,3].map(()=>new Uint32Array(8)), o=new Set(); for(const x of p){ const op=x&15,d=(x>>4)&3,s=(x>>8)&3,t=(x>>12)&3; if(op===1)r[d]=r[s].map((v,q)=>~(v&r[t][q])); else if(op===0)r[d]=IN[(x>>8)&7]; else if(op===2)r[d]=r[s]; else if(op===3)o.add(r[d].join()); } return o; };
const circ=A=>A.t.map(b=>A.hx===1?Uint16Array.from(b.match(/.{4}/g)||[],x=>parseInt(x,16)):U(b,Uint16Array));
const lists=A=>{ const RG=A.v===2?4:1, M=A.on.length/RG, W=U(A.w,Uint32Array), at=[]; for(let g=0;g<RG;g++){ at.push(new Set()); for(let k=0;k<M;k++) if(A.on[g*M+k])at[g].add(W.slice((g*M+k)*8,(g*M+k)*8+8).join()); } return at; };
const ent=m=>{ let n=0,h=0; for(const v of m.values())n+=v; for(const v of m.values()){ const p=v/n; h-=p*Math.log(p); } return Math.exp(h); };
const K=+(process.env.K||5), REF=process.env.REF||'/home/user/n717', REFPRE=process.env.REFPRE||'B-L12-';
for(const f of process.argv.slice(2)){ let h=720>>>0; const rnd=()=>{ h=(h+0x6D2B79F5)>>>0; let t=h; t=Math.imul(t^(t>>>15),t|1); t^=t+Math.imul(t^(t>>>7),t|61); return ((t^(t>>>14))>>>0)/4294967296; };
  const aIns=()=>((rnd()*5)|0)|(((rnd()*16)|0)<<4)|(((rnd()*16)|0)<<8)|(((rnd()*16)|0)<<12);
  const u=path.basename(f).replace(/^[AB]-L\d+-/,'').replace('.json',''), P=JSON.parse(JSON.parse(fs.readFileSync(f)).p), A=P.world.ask, R0=JSON.parse(JSON.parse(fs.readFileSync(path.join(REF,REFPRE+u+'.json'))).p).world.ask;
  const at=lists(R0), T=circ(A), puts=T.map(run), n=P.rows.length; let H=0,C=0; const all=new Map(), per=[0,1,2,3].map(()=>new Map());
  for(const R of P.rows){ const g=(R[20]|0)&3, p=T[R[18]]; for(const k of puts[R[18]]) if(at[g].has(k))H++; all.set(R[18],(all.get(R[18])||0)+1); per[g].set(R[18],(per[g].get(R[18])||0)+1);
    for(let j=0;j<K;j++){ const q=new Uint16Array(p.length); for(let i=0;i<q.length;i++)q[i]=aIns(); for(const k of run(q)) if(at[g].has(k))C++; } }
  const pr=per.filter(m=>m.size); console.log(path.basename(f).replace('.json','').padEnd(18),'creatures',n,'| FIXED-LIST held',(H/n).toFixed(2),'less chance',((H-C/K)/n).toFixed(2),'| VARIETY distinct circuits',all.size,'effective',ent(all).toFixed(1),'per region effective',(pr.reduce((a,m)=>a+ent(m),0)/pr.length).toFixed(1));
}
