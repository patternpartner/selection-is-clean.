// #590: per leg of the ZTENT phone night (out-phone/p590.jsonl): deep share zQ/zN, z8, building (deep-half) share, 7+ share and its deep
// rate, establishment, S, ticks, alive, inputs, slot-14 law. Then the registered line (legs 18-20 / 3-5) and the fallback against #586.
//   node lab/port/an-590night.js [p590] [pbp]
const fs=require('fs'),D=__dirname+'/out-phone/',u32=x=>{x=+x||0;return x<0?x+4294967296:x;};
function rd(N){const legs={};if(!fs.existsSync(D+N+'.jsonl'))return {};for(const l of fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n')){let r;try{r=JSON.parse(l)}catch(e){continue}if(!r.leg)continue;
 const g=legs[r.leg]=legs[r.leg]||{K:[],fin:null};if(r.K!==undefined&&!r.slots)g.K.push(r.K);if(r.slots)g.fin=r;}
 const o={};for(const l in legs){const g=legs[l],f=g.fin;if(!f)continue;const n=g.K.length,s=k=>f.slots.reduce((t,x)=>t+((x[12]||{})[k]||0),0);
  o[l]={K:n>1?(g.K[n-1]-g.K[0])*n/(n-1):0,S:f.slots.reduce((t,x)=>t+u32(x[3])-u32(x[4]),0),zN:s('zN'),zQ:s('zQ'),z8:s('z8'),bdH:s('bdH'),bdN:s('bdN'),wN1:s('wN1'),wN3:s('wN3'),wN7:s('wN7'),wD7:s('wD7'),est:s('est'),
   alive:f.slots.map(x=>x[2]),inp:f.slots.map(x=>x[10]),bec:f.slots.map(x=>(x[14]||{}).bec)};}return o;}
const N=process.argv[2]||'p590',P=process.argv[3]||'pbp',a=rd(N),b=rd(P),f=(x,d=3)=>isFinite(x)?x.toFixed(d):'-';
for(const l of Object.keys(a).map(Number).sort((x,y)=>x-y)){const x=a[l],w=x.wN1+x.wN3+x.wN7;
 console.log('leg',l,'K',Math.round(x.K),'S',(x.S/1e6).toFixed(1)+'M','zQ',(x.zQ/1e6).toFixed(1)+'M','deep share',f(x.zQ/x.zN),'z8',(x.z8/1e6).toFixed(1)+'M','building',f(x.bdH*128/x.bdN),'7+',f(x.wN7/w),'7+ deep',f(x.wD7/x.wN7),'est',x.est,
  'alive',x.alive.join('/'),'inputs',x.inp.join('/'),'bec',x.bec.join('/'));}
const pl=(o,L,k)=>L.reduce((t,l)=>t+(o[l]?o[l][k]:0),0),late=[18,19,20].filter(l=>a[l]),early=[3,4,5].filter(l=>a[l]);
if(late.length&&early.length){const r=(pl(a,late,'zQ')/pl(a,late,'zN'))/(pl(a,early,'zQ')/pl(a,early,'zN')),lo=Math.min(...late.map(l=>Math.min(...a[l].alive)));
 const fb=pl(a,late,'zQ')/pl(b,late,'zQ');
 console.log('LINE: deep share legs',late.join(','),'/ legs',early.join(','),'=',r.toFixed(3),r>=0.7?'(>= 0.7)':'(< 0.7)','| lowest alive late',lo,'| fallback: deep count per minute legs 18-20 vs #586',f(fb),'| building',f(pl(a,late,'bdH')*128/pl(a,late,'bdN')),'vs #586 0.129');}
