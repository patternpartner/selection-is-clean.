// #579: per leg as #578 (S, ticks, per tick, paid/step), plus per universe: S, alive at the read, the leg's history rows (min alive,
// births across the leg), and the cosmos law trial. Then the collapse line and B/A per leg.
const fs=require('fs'),D=__dirname+'/',R={};let line=[];
for(const X of ['A4','B4','B5','A5','A6','B6']){ if(!fs.existsSync(D+X+'.done')||!fs.existsSync(D+X+'.jsonl'))continue;
 const L=fs.readFileSync(D+X+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}}); const fin=L.filter(r=>r.slots).pop(), H=(L.find(r=>r.hist)||{}).hist||{};
 if(!fin){console.log(X,'NO FINAL READ');continue;} const K=L.filter(r=>r.K!==undefined&&!r.slots).map(r=>r.K);
 const sum=f=>fin.slots.reduce((a,s)=>a+f(s),0), ev=k=>sum(s=>((s[12]||{})[k]||0));
 const S=sum(s=>(s[3]|0)-(s[4]|0)), tk=K.length>1?Math.round((K[K.length-1]-K[0])*K.length/(K.length-1)):null;
 R[X]={S,ticks:tk,perTick:tk?Math.round(S/tk):null,paidPerStep:+(ev('paid')/Math.max(1,ev('steps'))).toFixed(4),U:{}};
 console.log(X,'S',(S/1e6).toFixed(1)+'M','ticks',tk,'perTick',R[X].perTick,'paid/step',R[X].paidPerStep);
 for(const s of fin.slots){ const name=s[0], law=s.find(x=>x&&typeof x==='object'&&!Array.isArray(x)&&'bec' in x)||{};
   const h=Array.isArray(H[name])?H[name]:[]; let lb=-1; for(let i=h.length-1;i>=0;i--) if(h[i][0]==='boot'){lb=i;break;}
   const rows=h.slice(lb+1).filter(r=>r[0]!=='boot'), mn=rows.length?Math.min(...rows.map(r=>r[2]),s[2]):s[2], births=rows.length?rows[rows.length-1][3]:null;
   R[X].U[name]={S:(s[3]|0)-(s[4]|0),alive:s[2],min:mn,births,bec:law.bec,trial:law.trial?law.trial.slice(0,4):null};
   console.log('  ',name,'S',(((s[3]|0)-(s[4]|0))/1e6).toFixed(0)+'M','alive',s[2],'minAlive',mn,'births',births,'rows',rows.length,'bec',law.bec,'trial',JSON.stringify(law.trial?law.trial.slice(0,4):null));
   if(mn<500||births===0) line.push(X+':'+name+(mn<500?' min '+mn:'')+(births===0?' no births':'')); } }
for(const i of [4,5,6]){ const a=R['A'+i],b=R['B'+i]; if(!a||!b)continue; console.log('leg',i,'B/A',(b.S/a.S).toFixed(3),'per tick',(b.perTick/a.perTick).toFixed(3),'ticks',(b.ticks/a.ticks).toFixed(3),'paid/step',(b.paidPerStep/a.paidPerStep).toFixed(3),
  'collective B/A',(b.U.collective&&a.U.collective)?(b.U.collective.S/a.U.collective.S).toFixed(3):'?'); }
console.log('collapse line crossed:',line.length?line.join('; '):'none');
// #643's request (after registration, reported, not a decision line): establishment per leg (ev.est / ev.estD summed over universes, since
// this leg's boot; #601c counts across reloads within the pools), per universe beside it.
for(const X of ['A4','B4','B5','A5','A6','B6']){ if(!fs.existsSync(D+X+'.done'))continue; const L=fs.readFileSync(D+X+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}});
 const f=L.filter(r=>r.slots).pop(); if(!f)continue; const e=k=>f.slots.reduce((a,s)=>a+((s[12]||{})[k]||0),0);
 console.log('est',X,e('est'),'estD',e('estD'),f.slots.map(s=>s[0]+':'+((s[12]||{}).est|0)+'/'+((s[12]||{}).estD|0)).join(' ')); }
