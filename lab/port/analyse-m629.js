// #575: per run of out-m629, S = sum over universes of n - boot at the final sample (new to each universe since this boot), per real
// hour over SECS (1,500); ticks this run = (K at the last minute - K at the first) * n/(n-1) (K is lifetime ticks summed); ev.full;
// memory peak; restored. Then per state r = mean B / mean A and the geometric mean over states.   node lab/port/analyse-m629.js
const fs=require('fs'),D=__dirname+'/out-m629/',R={};
for(const f of fs.readdirSync(D).filter(f=>f.endsWith('.jsonl')).sort()){const n=f.slice(0,-6);
 const L=fs.readFileSync(D+f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}});const fin=L.filter(r=>r.slots).pop();
 if(!fin){console.log(n,'NO FINAL');continue;}const K=L.filter(r=>r.K!==undefined&&!r.slots).map(r=>r.K);
 const S=fin.slots.reduce((a,s)=>a+(s[3]|0)-(s[4]|0),0),tk=K.length>1?Math.round((K[K.length-1]-K[0])*K.length/(K.length-1)):null;
 let mem=0;if(fs.existsSync(D+n+'.mem'))for(const l of fs.readFileSync(D+n+'.mem','utf8').split('\n')){const m=l.match(/total=(\d+)/);if(m)mem=Math.max(mem,+m[1]);}
 const full=fin.slots.reduce((a,s)=>a+((s[12]||{}).full||0),0);
 R[n]={S,perHour:Math.round(S/1500*3600),ticks:tk,perTick:tk?Math.round(S/tk):null,full,mem,restored:fin.slots.map(s=>s[6]).join('/'),alive:fin.slots.map(s=>s[2]).join('/'),host:(fs.readFileSync(D+n+'.host','utf8').match(/v\d+/)||[''])[0]};
 console.log(n,JSON.stringify(R[n]));}
let g=1,k=0;for(const st of ['s3','s4']){const m=a=>{const v=Object.keys(R).filter(n=>n.startsWith(st+a)).map(n=>R[n].perHour);return v.length?v.reduce((x,y)=>x+y,0)/v.length:null};
 const A=m('a'),B=m('b');if(A&&B){const r=B/A;g*=r;k++;console.log(st,'B/A per hour',r.toFixed(3));}}
if(k)console.log('geometric mean over',k,'states',Math.pow(g,1/k).toFixed(3),'(rule: >= 1.10 -> #long takes the #623 values)');
