// pooled B/A over legs FROM..TO (default 4 6), with the building share and the lowest living count
const fs=require('fs'),D=(process.env.O||__dirname)+'/',[F,T]=[+process.argv[2]||4,+process.argv[3]||6],P={A:{},B:{}},low={A:1e9,B:1e9};
for(let L=F;L<=T;L++)for(const a of ['A','B']){ if(!fs.existsSync(D+'leg'+L+'.done'))continue; const R=fs.readFileSync(D+a+'-leg'+L+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots&&r.slots[0][12]),b=R[R.length-1];
 for(const x of b.slots){ low[a]=Math.min(low[a],x[2]); for(const k in x[12]) if(typeof x[12][k]==='number')P[a][k]=(P[a][k]||0)+x[12][k]; } }
const r=k=>(P.B[k]/P.A[k]).toFixed(3); console.log('legs',F,T,'B/A count',r('zN'),'deep',r('zQ'),'under 8th',r('z8'),'building',((P.B.bdH/P.B.bdN)/(P.A.bdH/P.A.bdN)).toFixed(3),'est',r('est'),'steps',r('steps'),'runs',r('runs'),'paid',r('paid'),'income',r('income'),'| lowest',low.A,low.B);
