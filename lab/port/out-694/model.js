// #694: does a prediction game keep climbing? P players on a torus-free random mixing world; strategies = tables over n input bits: bit 0 role, then newest moves (partner's, own, partner's, own...).
//   N=8 P=1700 GENS=400 ROUNDS=32 NOISE=0.01 KEEP=0.9 SEED=1 node model.js      prints, every tenth of the run: inputs used, distinct, win rate of now against each earlier sample
const E=process.env, n=+E.N||8, P=+E.P||1700, G=+E.GENS||400, R=+E.ROUNDS||32, NO=+E.NOISE||0.01, SEED=+E.SEED||1, SZ=1<<n, W=Math.max(1,SZ>>>5), LOCAL=+(E.LOCAL||0), pay=+(E.INC||0);
let h=SEED*2654435761>>>0; const rnd=()=>{ h=(h+0x6D2B79F5)>>>0; let t=Math.imul(h^(h>>>15),1|h); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; };
const inp=[]; for(let j=0;j<n;j++){ const w=new Uint32Array(W); for(let k=0;k<SZ;k++) if((k>>j)&1)w[k>>>5]|=1<<(k&31); inp.push(w); }
const nand=(a,b)=>a.map((x,q)=>~(x&b[q])), word=()=>{ let w=inp[Math.floor(rnd()*n)].slice(); const d=1+Math.floor(rnd()*rnd()*12); for(let q=0;q<d;q++){ let v=inp[Math.floor(rnd()*n)]; if(rnd()<.4)v=nand(v,inp[Math.floor(rnd()*n)]); w=nand(w,v); } return w; };
const bit=(s,k)=>(s[k>>>5]>>>(k&31))&1, mask=SZ-1;
// matcher a against mismatcher b, R rounds; returns the matcher's wins
function match(a,b){ let ha=0, hb=0, win=0; for(let r=0;r<R;r++){ let x=bit(a,(ha<<1)&mask), y=bit(b,((hb<<1)|1)&mask); if(NO){ if(rnd()<NO)x^=1; if(rnd()<NO)y^=1; } if(x===y)win++; ha=(ha<<2)|(x<<1)|y; hb=(hb<<2)|(y<<1)|x; } return win/R; }
const used=s=>{ let c=0; for(let j=0;j<n;j++){ let d=false; for(let k=0;k<SZ&&!d;k++) if(!((k>>j)&1)&&bit(s,k)!==bit(s,k|(1<<j)))d=true; if(d)c++; } return c; };
let pop=Array.from({length:P},()=>new Uint32Array(W)); let sc=new Float64Array(P).fill(.5), age=new Float64Array(P); const snaps=[], TICKS=10, D=Math.floor(P/TICKS);   // a generation = TICKS steps; each step a tenth of the crowd is replaced
const t0=Date.now(), nb=i=>LOCAL?((i+1+Math.floor(rnd()*LOCAL))%P):Math.floor(rnd()*P);
for(let g=1;g<=G;g++){ for(let t=0;t<TICKS;t++){
    for(let i=0;i<P;i++){ const j=nb(i); if(i===j)continue; const m=match(pop[i],pop[j]); sc[i]=sc[i]*.9+.1*m; sc[j]=sc[j]*.9+.1*(1-m); age[i]++; }
    const s2=Array.from(sc,(x,i)=>x+(pay?pay*(rnd()+rnd()+rnd()-1.5):0)), ord=[...Array(P).keys()].filter(i=>age[i]>=3).sort((a,b)=>s2[b]-s2[a]).slice(0,D);   // parents: the best recent scores, with INC of noise standing for the income that is not the game
    if(!ord.length)continue; for(let q=0;q<D;q++){ const p=ord[q%ord.length], d=Math.floor(rnd()*P); if(LOCAL===0||true){ const u=rnd(); let s=pop[p]; if(u<.05){ s=s.slice(); const k=Math.floor(rnd()*SZ); s[k>>>5]^=1<<(k&31); } else if(u<.08)s=nand(s,word()); else if(u<.09)s=word(); pop[d]=s; sc[d]=.5; age[d]=0; } } }
  if(g%Math.max(1,Math.floor(G/10))===0){ const cur=Array.from({length:200},()=>pop[Math.floor(rnd()*P)]), row=snaps.map(S=>{ let w=0; for(let q=0;q<600;q++){ const a=cur[q%200], b=S[Math.floor(rnd()*200)]; w+=q&1?match(a,b):1-match(b,a); } return w/600; }); snaps.push(cur);
    const key=new Set(pop.map(s=>s.join())); let u=0; for(let q=0;q<100;q++)u+=used(cur[q])/100; console.log('gen',String(g).padStart(5),'inputs used',u.toFixed(2),'distinct',key.size,'| now against earlier',row.map(x=>x.toFixed(2)).join(' ')); } }
console.log('seconds',((Date.now()-t0)/1000).toFixed(0));
