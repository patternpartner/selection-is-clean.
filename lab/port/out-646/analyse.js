const fs=require('fs'), O=__dirname; const rd=f=>fs.readFileSync(O+'/'+f+'.jsonl','utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){}}).filter(r=>r&&r.slots);
const V={a:[],b:[]}, Z={a:[],b:[]};
for(const R of ['a1','b1','b2','a2','b3','a3','a4','b4']){ if(!fs.existsSync(O+'/'+R+'.done'))continue; const L=rd(R), i=L.findIndex(r=>r.t>=600), B=L.at(-1);
  const late=(B.S-L[i].S)/1e6, z=B.slots.reduce((x,s)=>x+(s[12].z255||0),0); V[R[0]].push(late); Z[R[0]].push(z);
  console.log(R,'late',late.toFixed(1)+'M','whole',(B.S/1e6).toFixed(1)+'M','ticks',B.K-L[0].K,'alive',Math.round(B.slots.reduce((x,s)=>x+s[2],0)/B.slots.length),'est',B.slots.reduce((x,s)=>x+(s[12].est||0),0),fs.readFileSync(O+'/'+R+'.host','utf8').split(' ')[1]); }
const m=a=>a.reduce((x,v)=>x+v,0)/a.length, v=a=>a.reduce((x,y)=>x+(y-m(a))**2,0)/(a.length-1);
if(V.a.length>1&&V.b.length>1){ const t=(m(V.b)-m(V.a))/Math.sqrt(v(V.a)/V.a.length+v(V.b)/V.b.length); console.log('ratio',(m(V.b)/m(V.a)).toFixed(3),'t',t.toFixed(2),'z255 ratio',(m(Z.b)/m(Z.a)).toFixed(3),'n',V.a.length,V.b.length); }
