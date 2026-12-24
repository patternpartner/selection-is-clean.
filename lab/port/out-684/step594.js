// #594: leg 6 against leg 14 inside each arm (out-681/r594A, r594B), per unit of running time = raw earnings / mean program length ratio (len.js's ruler)
const fs=require('fs'),O=__dirname+'/../out-681/',U=['collective','u0','u1'],mean=a=>a.reduce((s,x)=>s+x,0)/a.length,gm=a=>Math.exp(a.reduce((s,x)=>s+Math.log(x),0)/a.length),M={};
const L=(d,f,u)=>{ const P=JSON.parse(JSON.parse(fs.readFileSync(d+'/'+f+'-'+u+'.json')).p),G=JSON.parse(fs.readFileSync(d+'/'+f+'-'+u+'.germ')).g,o=P.obj.vmProgram;
  return mean(P.rows.map((R,i)=>(R[16]>=0?P.run[R[16]]:(o&&o.i[i]>=0?o.t[o.i[i]]:G.vmProgram)).length)); };
const rd=n=>{ try{ const r=JSON.parse(fs.readFileSync(O+n+'.json')); return r.errs?null:r; }catch(e){ return null; } };
for(const a of ['A','B']){ const d='/home/user/p594/'+a, pu=[], raw=[];
  for(const u of U){ const R=['X','Y'].flatMap(h=>[1,2].map(s=>rd('r594'+a+'-e'+h+'-'+u+'-'+s))).filter(Boolean); if(!R.length)continue; const e=gm(R.map(r=>r.earn[1].perCreature)), l=L(d,'n14',u)/L(d,'n06',u), z=rd('r594'+a+'-enull-'+u+'-1');
    pu.push(e/l); raw.push(e); console.log(a,u.padEnd(10),'raw',e.toFixed(3),'len',l.toFixed(3),'per unit',(e/l).toFixed(3),'null',z?z.earn[1].perCreature.toFixed(3):'-','runs',R.length,'(per run '+R.map(r=>(r.earn[1].perCreature/l).toFixed(3)).join(' ')+')'); }
  M[a]=gm(pu); console.log(a,'MEAN STEP per unit',M[a].toFixed(3),'raw',gm(raw).toFixed(3),'of',pu.length,'universes'); }
console.log('B',M.B.toFixed(3),'against A + 0.05 =',(M.A+0.05).toFixed(3),'->',M.B<M.A+0.05?'DROP (mean step)':'mean step line passes');
