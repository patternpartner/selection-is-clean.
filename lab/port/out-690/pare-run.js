// #690: THE SMALLEST WORKING VERSION of a creature. Start from #689's single knock-outs. Repeat: order what is left by its single knock-out income (given
// everything already off), switch off growing prefixes of that order in one run, keep the longest prefix with income >= KEEP; then singles again. Stop when no
// further instruction can go. FROM=#689 result, X=save, SEED.  Resumable: state is written after every run.
const fs=require('fs'),cp=require('child_process'),E=process.env,K=JSON.parse(fs.readFileSync(E.FROM)),KEEP=+E.KEEP||0.93,OUT=E.OUT; let S; try{ S=JSON.parse(fs.readFileSync(OUT)); }catch(e){ S={from:E.FROM.split('/').pop(),len:K.len,off:[],kept:1,rounds:[],singles:K.w,done:false}; }
const go=off=>{ const r=JSON.parse(cp.execFileSync(process.execPath,[__dirname+'/pare.js'],{env:{...E,OFF:JSON.stringify(off)},maxBuffer:1<<26,stdio:['ignore','pipe','inherit']})); if(JSON.stringify(r.prog)!==JSON.stringify(K.prog))throw new Error('another parent'); return r; }, save=()=>fs.writeFileSync(OUT,JSON.stringify(S));
while(!S.done&&S.rounds.length<8){ const left=[...Array(K.len).keys()].filter(i=>!S.off.includes(i));
  if(!S.singles){ const r=go(left.map(i=>S.off.concat(i))); S.singles=[]; left.forEach((i,q)=>{ S.singles[i]=r.w[q]; }); save(); }
  const ord=left.filter(i=>S.singles[i]>=KEEP-.03).sort((a,b)=>S.singles[b]-S.singles[a]); if(!ord.length){ S.done=true; save(); break; }
  const r=go(ord.map((_,k)=>S.off.concat(ord.slice(0,k+1)))); let k=0; r.w.forEach((x,q)=>{ if(x>=KEEP)k=q+1; }); S.rounds.push({ord,w:r.w,sd:r.sd,k}); if(k===0)S.done=true; else { S.off=S.off.concat(ord.slice(0,k)); S.kept=r.w[k-1]; S.singles=null; } save(); }
if(!S.off.length)S.check=1; else { const r=JSON.parse(cp.execFileSync(process.execPath,[__dirname+'/pare.js'],{env:{...E,OFF:JSON.stringify([S.off,S.off,S.off,S.off]),C:'25'},maxBuffer:1<<26,stdio:['ignore','pipe','inherit']})); S.check=+(r.w.reduce((a,b)=>a+b,0)/4).toFixed(3); }
S.min=K.len-S.off.length; S.done=true; save();
