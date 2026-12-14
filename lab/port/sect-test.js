const fs=require('fs'); const code=fs.readFileSync(require('path').join(__dirname,'..','..','engine.html'),'utf8'); const m=code.match(/function taskSect\(ex,ey\)[\s\S]*?\n  return Math\.floor\(\(Math\.atan2\(ey,ex\)\+Math\.PI\)\*4\/Math\.PI\)&7; \}/)[0];
const taskSect=eval('('+m+')'); const ref=(ex,ey)=>Math.floor((Math.atan2(ey,ex)+Math.PI)*4/Math.PI)&7;
let n=0,bad=0; const R=()=>Math.random()*2-1; const vals=[0,-0,1e-300,-1e-300,1,-1,0.5,-0.5,1e-9,-1e-9,1+1e-15,-(1+1e-15),1-1e-15,3,-3];
for(const a of vals)for(const b of vals){ n++; if(taskSect(a,b)!==ref(a,b)){bad++; if(bad<5)console.log('bad',a,b,taskSect(a,b),ref(a,b));} }
for(let k=0;k<2e7;k++){ let ex=R()*40, ey=R()*40; const u=k%6; if(u===1)ey=ex*(1+(R()*1e-12)); else if(u===2)ey=-ex*(1+R()*1e-8); else if(u===3)ey=R()*1e-10; else if(u===4)ex=R()*1e-10; else if(u===5){ex=Math.round(ex);ey=Math.round(ey);}
  n++; if(taskSect(ex,ey)!==ref(ex,ey)){bad++; if(bad<5)console.log('bad',ex,ey,taskSect(ex,ey),ref(ex,ey));} }
console.log(JSON.stringify({n,bad}));
