# #746: LESS THROWN AWAY, the same world. python3 garbage.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# a save wrote every circuit out whole, each into a new array, to set it beside the one before (#841: a third of all that is thrown away): two that take turns
r("function askFlat(p){ if(p.b===undefined)return p.raw; const a=new Uint16Array(p.length); let f=0;","function askFlat(p,o){ if(p.b===undefined)return p.raw; const a=o!==undefined?o.subarray(0,p.length):new Uint16Array(p.length); let f=0;")
r("let last=null, lf=null; for(const p of [...m.keys()].sort(askCmp)){ if(last===null||askCmp(p,last)!==0){ const f=askFlat(p),","let last=null, lf=null, big=1; for(const p of m.keys())if(p.length>big)big=p.length; const two=[new Uint16Array(big),new Uint16Array(big)]; let tw=0; for(const p of [...m.keys()].sort(askCmp)){ if(last===null||askCmp(p,last)!==0){ const f=askFlat(p,two[tw^=1]),")
i=s.index("  /* #605: the kept pools are staged in typed columns"); j=s.index("  tLastK.fill(-1); tRT.fill(-1); tEv.rebuilds=",i)
s=s[:i]+"""  /* #605, #746: the kept pools move column by column through one staging array that is kept (twelve new ones a rebuild were a quarter of all that was thrown away, #841); the same values, the same places */
  const n=keep.length; if(rbK===null||rbK.length<n){ const c=Math.max(1024,TASK_NF>>TASK_KEEPSH,n); rbK=new Uint32Array(c); rbH=new Int32Array(c); rbT=new Int32Array(c); rbV=new ArrayBuffer(c*8); } const K=rbK, H=rbH, T0=rbT;
  for(let q=0;q<n;q++){ T0[q]=keep[q]; K[q]=tKey[keep[q]]; } tKey.fill(0); tSlotN=0;
  for(let q=0;q<n;q++){ const key=K[q]; let h=Math.imul(key,2654435761)>>>TASK_NFS; while(tKey[h]!==0)h=(h+1)&(TASK_NF-1); tKey[h]=key; H[q]=h; tSlots[tSlotN++]=h; }
  const move=c=>{ const v=new c.constructor(rbV,0,n); for(let q=0;q<n;q++)v[q]=c[T0[q]]; c.fill(0); for(let q=0;q<n;q++)c[H[q]]=v[q]; };
  move(tBW); move(tNW); move(TASK_SZ); move(tCap); move(tRes); move(tE); move(tN); move(tSeen); move(tLastPaid); if(TASK_OPEN){ move(oM); move(oC); } if(TASK_LAZYR)for(let q=0;q<n;q++)tResAt[H[q]]=tRefillN;
"""+s[j:]
r("function taskRebuild5(){","let rbK=null, rbH=null, rbT=null, rbV=null; function taskRebuild5(){")
open(sys.argv[2],'w').write(s)
