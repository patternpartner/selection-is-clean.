// #588: per leg of each arm (out-588/{A,B}-legL.jsonl): ticks within the leg, S (n - boot), zQ, zLo, word-count shares, deep-half share,
// alive, inputs, slot-14 trial; then the registered rule on legs 2-3 pooled.   node lab/port/out-588/an.js
const fs=require('fs'),D=__dirname+'/',u32=x=>{x=+x||0;return x<0?x+4294967296:x;},out={A:{},B:{}};
for(const a of ['A','B'])for(let L=1;L<=6;L++){const f=D+a+'-leg'+L+'.jsonl';if(!fs.existsSync(f))continue;const R=fs.readFileSync(f,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return{}}});
 const K=R.filter(r=>r.K!==undefined&&!r.slots).map(r=>r.K),fin=R.filter(r=>r.slots).pop();if(!fin)continue;const n=K.length,k=n>1?(K[n-1]-K[0])*n/(n-1):0,s=q=>fin.slots.reduce((t,x)=>t+((x[12]||{})[q]||0),0);
 const S=fin.slots.reduce((t,x)=>t+u32(x[3])-u32(x[4]),0),w=s('wN1')+s('wN3')+s('wN7');
 const o=out[a][L]={K:k,S,zQ:s('zQ')};
 console.log(a,'leg',L,'K',Math.round(k),'S',(S/1e6).toFixed(1)+'M','zQ',(o.zQ/1e6).toFixed(1)+'M','zQ/tick',Math.round(o.zQ/Math.max(1,k)),'deep/new',(s('zQ')/Math.max(1,s('zN'))).toFixed(3),
  '7+ of new',(s('wN7')/Math.max(1,w)).toFixed(3),'deep 7+',(s('wD7')/Math.max(1,s('wN7'))).toFixed(3),'deep 1-2',(s('wD1')/Math.max(1,s('wN1'))).toFixed(3),'halves',(s('bdH')*128/Math.max(1,s('bdN'))).toFixed(3),
  'est',s('est'),'alive',fin.slots.map(x=>x[2]).join('/'),'restored',fin.slots.map(x=>x[6]).join('/'),'inputs',fin.slots.map(x=>x[10]).join('/'),'bec',fin.slots.map(x=>(x[14]||{}).bec).join('/'));}
const L=[2,3].filter(l=>out.A[l]&&out.B[l]);if(L.length){const t=(a,q)=>L.reduce((s,l)=>s+out[a][l][q],0);
 const zm=t('B','zQ')/t('A','zQ'),sm=t('B','S')/t('A','S'),zt=(t('B','zQ')/t('B','K'))/(t('A','zQ')/t('A','K'));
 console.log('legs',L.join(','),'zQ B/A per minute',zm.toFixed(3),'per tick',zt.toFixed(3),'| S B/A per minute',sm.toFixed(3),'->',zm<1.1?'FAILS':(zm>=1.5&&sm>=0.8?'PASSES (if no universe under 500)':'BETWEEN: one more pair, cores swapped'));}
