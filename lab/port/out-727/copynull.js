// #827 (measuring session): COPY-ONLY NULL for #727's rulers. Takes a save and, with no mutation and no new circuit, lets R random
// living creatures (R = F x population) each take the circuit of the most able of 60 random askers of its own region (able = skills
// held on its region's list, as read.js counts them). Writes a new save that the unchanged readers can read.   F=1 SEED=1 node copynull.js in.json out.json
const fs=require('fs'); const U=(s,C)=>{ const b=Buffer.from(s,'base64'), a=new Uint8Array(b.length); a.set(b); return new C(a.buffer); };
const [inp,out]=process.argv.slice(2), F=+(process.env.F||1); let sd=+(process.env.SEED||1); const rnd=()=>{ sd=(sd*1103515245+12345)&0x7fffffff; return sd/0x80000000; };
const O=JSON.parse(fs.readFileSync(inp)), P=JSON.parse(O.p), A=P.world.ask, RG=A.v===2?4:1, M=A.on.length/RG, W=U(A.w,Uint32Array), T=require('../ask-unpack.js')(A);
const IN=[]; for(let v=0;v<8;v++){ const w=new Uint32Array(8); for(let x=0;x<8;x++)w[x]=v<5?[0xAAAAAAAA,0xCCCCCCCC,0xF0F0F0F0,0xFF00FF00,0xFFFF0000][v]:((x>>(v-5))&1?0xFFFFFFFF:0); IN.push(w); }
const at=[]; for(let g=0;g<RG;g++){ at.push(new Set()); for(let k=0;k<M;k++) if(A.on[g*M+k])at[g].add(W.slice((g*M+k)*8,(g*M+k)*8+8).join()); }
const cache=new Map(), held=(c,g)=>{ const key=c*8+g; let h=cache.get(key); if(h!==undefined)return h; const r=[0,1,2,3].map(()=>new Uint32Array(8)); const o=new Set(); for(const x of T[c]){ const op=x&15,d=(x>>4)&3,s=(x>>8)&3,t=(x>>12)&3; if(op===1)r[d]=r[s].map((v,q)=>~(v&r[t][q])); else if(op===0)r[d]=IN[(x>>8)&7]; else if(op===2)r[d]=r[s]; else if(op===3)o.add(r[d].join()); } h=0; for(const k of o) if(at[g].has(k))h++; cache.set(key,h); return h; };
const rows=P.rows, n=rows.length, byg=Array.from({length:RG},()=>[]); rows.forEach((R,i)=>byg[RG>1?R[20]|0:0].push(i));
const R=Math.round(F*n); for(let j=0;j<R;j++){ const i=(rnd()*n)|0, g=RG>1?rows[i][20]|0:0, pool=byg[g]; let best=-1,bc=rows[i][18]; for(let q=0;q<60;q++){ const c=rows[pool[(rnd()*pool.length)|0]][18], h=held(c,g); if(h>best){best=h;bc=c;} } rows[i][18]=bc; }
O.p=JSON.stringify(P); fs.writeFileSync(out,JSON.stringify(O)); console.error('copied',R,'of',n);
