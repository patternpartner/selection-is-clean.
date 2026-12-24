// #591: the time-shift contests on #590's night snapshots (saves in /home/user/p591, contests in out-681/q*). Rule: out-681/PREREG.md (night lines), #591 message.
// ADAPTING = per unit of running time above 1.05 and above its null in 2 of 3 universes. Per unit = raw earnings ratio / mean program length ratio (len.js's ruler).
const fs=require('fs'),S=process.argv[2]||'/home/user/p591',O=__dirname+'/../out-681/',U=['collective','u0','u1'],mean=a=>a.reduce((s,x)=>s+x,0)/a.length,gm=a=>Math.exp(a.reduce((s,x)=>s+Math.log(x),0)/a.length);
const len={},L=(f,u)=>{ const k=f+u; if(len[k])return len[k]; const P=JSON.parse(JSON.parse(fs.readFileSync(S+'/'+f+'-'+u+'.json')).p),G=JSON.parse(fs.readFileSync(S+'/'+f+'-'+u+'.germ')).g,o=P.obj.vmProgram;
  const pr=P.rows.map((R,i)=>R[16]>=0?P.run[R[16]]:(o&&o.i[i]>=0?o.t[o.i[i]]:G.vmProgram)); return len[k]=mean(pr.map(p=>p.length)); };
const rd=n=>{ try{ const r=JSON.parse(fs.readFileSync(O+n+'.json')); return r.errs?null:r; }catch(e){ return null; } };
const P=[['q0','n02','n05'],['q1','n05','n08'],['q2','n08','n11'],['q3','n11','n14'],['q4','n14','n17'],['q5','n17','n20'],['q6','n05','n20']],res={};
for(const [q,a,b] of P){ res[q]={}; let ad=0; const row=[];
  for(const u of U){ const R=['X','Y'].flatMap(h=>[1,2].map(s=>rd(q+'-e'+h+'-'+u+'-'+s))).filter(Boolean); if(!R.length){ row.push(u+' -'); continue; }
    const e=gm(R.map(r=>r.earn[1].perCreature)), z=rd(q+'-enull-'+u+'-1'), zn=z?z.earn[1].perCreature:1, l=L(b,u)/L(a,u), pu=e/l, ok=pu>1.05&&pu>zn&&pu>1/zn; if(ok)ad++;
    res[q][u]={raw:e,len:l,pu,null:zn,n:R.length}; row.push(`${u} raw ${e.toFixed(3)} len ${l.toFixed(3)} per-unit ${pu.toFixed(3)} null ${zn.toFixed(3)} runs ${R.length}${ok?' *':''}`); }
  res[q].adapting=ad>=2; console.log(q,a+'>'+b,(ad>=2?'ADAPTING':'not'),'('+ad+'/3)\n  '+row.join('\n  ')); }
const steps=['q1','q2','q3','q4','q5'], na=steps.filter(q=>res[q].adapting).length, late=['q3','q4','q5'].filter(q=>res[q].adapting).length;
console.log('consecutive adapting',na,'of 5; late (q3-q5)',late,'->',na>=4?'CONTINUING':late<=1?'ENDED':'MIXED');
let cum=0; for(const u of U){ const prod=steps.reduce((p,q)=>p*(res[q][u]?res[q][u].raw:NaN),1), m=res.q6[u]?res.q6[u].raw:NaN, ok=m>=0.85*prod; if(ok)cum++; console.log('cumulative',u,'q6 raw',m.toFixed(3),'product',prod.toFixed(3),'ratio',(m/prod).toFixed(3),ok?'ok':''); }
console.log('CUMULATIVE',cum>=2?'yes':'no','('+cum+'/3)');
for(const q of [...steps,'q6','q0'])console.log(q,'geo raw',gm(U.map(u=>res[q][u]?res[q][u].raw:1)).toFixed(3),'per unit',gm(U.map(u=>res[q][u]?res[q][u].pu:1)).toFixed(3));
// the engine session's request (00:51 UTC): a universe-step under 0.95 per unit in ALL its runs (a step backward)
for(const [q,a,b] of P)for(const u of U){ const R=['X','Y'].flatMap(h=>[1,2].map(s=>rd(q+'-e'+h+'-'+u+'-'+s))).filter(Boolean); if(R.length<4)continue; const l=L(b,u)/L(a,u), v=R.map(r=>r.earn[1].perCreature/l);
  if(v.every(x=>x<0.95))console.log('BACKWARD',q,u,'per unit in all runs',v.map(x=>x.toFixed(3)).join(' ')); }
