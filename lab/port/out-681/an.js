// verdict of a contest set: node an.js LABEL
const fs=require('fs'),L=process.argv[2]||'p1',U=['collective','u0','u1'],D=__dirname+'/'; const lg=p=>Math.log(Math.max(.001,p)/Math.max(.001,1-p)), rd=n=>{ try{ return JSON.parse(fs.readFileSync(D+L+'-'+n+'.json')); }catch(e){ return null; } };
let band=0,bandB=0,bad=0; const ok=r=>{ if(!r||r.errs||r.boot.why!=='ok'||Math.abs(+r.trajProg.split(' ')[0]-.5)>.011){ bad++; return false; } return true; };
for(const u of U)for(const s of [1,2]){ const r=rd('null-'+u+'-'+s); if(!ok(r))continue; band=Math.max(band,Math.abs(lg(r.shareYprog))); bandB=Math.max(bandB,Math.abs(lg(r.shareY))); console.log('null',u,s,r.trajProg,'alive',r.alive.slice(0,3).join('/')); }
console.log('band',band.toFixed(3),'(body',bandB.toFixed(3)+')'); const V=[];
for(const u of U){ const m={}; for(const h of ['X','Y']){ const R=[1,2].map(s=>rd('c'+h+'-'+u+'-'+s)).filter(ok); m[h]=R.reduce((t,r)=>t+lg(r.shareYprog),0)/R.length; for(const r of R)console.log(u,'home',h,'seed',r.seed,'later share',r.trajProg,'| body',r.shareY,'cross',r.cross,'alive',r.alive.slice(0,3).join('/'),'births',r.births.slice(0,2).join('/')); }
  const v=m.X>band&&m.Y>band?'LATER WINS':m.X<-band&&m.Y<-band?'EARLIER WINS':(m.X*m.Y<0&&Math.abs(m.X)>band&&Math.abs(m.Y)>band)?'HOME EFFECT':'EVEN'; V.push(v); console.log('==',u,'home X',m.X.toFixed(3),'home Y',m.Y.toFixed(3),v); }
const c={}; V.forEach(v=>c[v]=(c[v]||0)+1); console.log('PAIR',(Object.entries(c).find(([k,n])=>n>=2)||['MIXED'])[0],'invalid',bad);
