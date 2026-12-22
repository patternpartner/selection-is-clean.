// #658 decision set, by PREREG-set.md: per pair, zQ and S over legs 3-4 B/A, mean inputs held at the end of leg 4, min alive at each B leg end
const fs=require('fs');
const last=f=>{ if(!fs.existsSync(f))return null; const R=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.slots); return R.length?R[R.length-1]:null; };
const zq=b=>b.slots.reduce((s,x)=>s+((x[12]&&x[12].zQ)||0),0);
let pass=0,n=0;
for(const P of (process.env.PAIRS||"2,3,4").split(",").map(Number)){ const d=`set${P}`, g=(a,L)=>last(`${d}/${a}-leg${L}.jsonl`);
  const ok=[3,4].every(L=>g('A',L)&&g('B',L)); if(!ok||!fs.existsSync(`${d}/A-leg4.done`)){console.log(`pair ${P}: incomplete`);continue;}
  const Z=a=>zq(g(a,3))+zq(g(a,4)), S=a=>g(a,3).S+g(a,4).S, mn=b=>b.slots.reduce((s,x)=>s+x[10],0)/b.slots.length;
  const zr=Z('B')/Z('A'), sr=S('B')/S('A'), nA=mn(g('A',4)), nB=mn(g('B',4)), inT=x=>{const t=x[14]&&x[14].trial; return !!(t&&t[0]==='BIRTH_ENERGY_COST'&&+t[2]>0.25);}, dips=a=>[1,2,3,4].flatMap(L=>g(a,L).slots.filter(x=>x[2]<500)), minB=Math.min(...dips('B').filter(x=>!inT(x)).map(x=>x[2]),1e9), tA=dips('A').filter(inT).length, tB=dips('B').filter(inT).length;
  const hosts=[...new Set(fs.readdirSync(d).filter(f=>f.endsWith('.host')).map(f=>fs.readFileSync(`${d}/${f}`,'utf8')))].length;
  const p=zr>=1.5, gd=sr>=0.85&&nB>=nA-0.25&&minB>=500&&tB<=tA+2&&hosts===1; n++; if(p&&gd)pass++;
  console.log(`pair ${P}: zQ B/A ${zr.toFixed(3)} (>=1.5 ${p}) | S B/A ${sr.toFixed(3)} | inputs A ${nA.toFixed(2)} B ${nB.toFixed(2)} | B under 500 outside a trial: ${minB<1e9?minB:'none'} | trial dips A ${tA} B ${tB} | hosts ${hosts} | guards ${gd}`); }
console.log(`${pass} of ${n} complete pairs pass primary and guards`);
