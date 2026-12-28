#!/usr/bin/env python3
# #737: the word world for less, bit for bit the same. python3 fastw.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# 1. a word of the first 32 rows was made on every output, for the sound (sim.worker.js, score()) and nothing else: now made when somebody listens, off the published word (tLastW)
r("if(oCanOn){ let v=0; for(let q=0;q<32;q++){ const k=oRow[q]; v|=((oW[D+(k>>>5)]>>>(k&31))&1)<<q; } tLast[i]=v>>>0; } else tLast[i]=oW[D]; if(TASK_GLOW===2)lightEmit(i,D,WD,tLastK[i]);   // the first 32 rows, for the sound and the display only: the open world never reads tLast","if(!oCanOn)tLast[i]=oW[D]; if(TASK_GLOW===2)lightEmit(i,D,WD,tLastK[i]);   // #737: tLast is for the sound only and is made when somebody listens (tLastW)")
r("if(oCanOn){ let v=0; for(let q=0;q<32;q++){ const k=oRow[q]; v|=((oW[D+(k>>>5)]>>>(k&31))&1)<<q; } tLast[i]=v>>>0; } else tLast[i]=oW[D]; tLastK[i]=T; }","if(!oCanOn)tLast[i]=oW[D]; tLastK[i]=T; }")
r("function taskRebuild5(){ const keep=[];","function tLastW(i){ if(!oCanOn)return tLast[i]>>>0; const b=i*OWM; let v=0; for(let q=0;q<32;q++){ const k=oRow[q]; v|=((oL[b+(k>>>5)]>>>(k&31))&1)<<q; } return v>>>0; }   /* #737: the first 32 rows of what creature i last showed, for the sound */\nfunction taskRebuild5(){ const keep=[];")
# 2. the rebuild's order: the last paid first, by counting and not by comparing (ages are under 1,000 ticks); the same order, ties in the order they stood
r("function taskRebuild5(){ const keep=[]; for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tick-tLastPaid[T]<1000)keep.push(T); }\n  keep.sort((a,b)=>tLastPaid[b]-tLastPaid[a]); if(keep.length>(TASK_NF>>TASK_KEEPSH))keep.length=TASK_NF>>TASK_KEEPSH;",
"""function taskKeep(){ const C=new Int32Array(1001); let m=0; for(let n=0;n<tSlotN;n++){ const a=tick-tLastPaid[tSlots[n]]; if(a<0)return null; if(a<1000){ C[a+1]++; m++; } } for(let a=0;a<1000;a++)C[a+1]+=C[a]; const K=new Int32Array(m); for(let n=0;n<tSlotN;n++){ const T=tSlots[n], a=tick-tLastPaid[T]; if(a<1000)K[C[a]++]=T; } return K; }   /* #737: those paid within 1,000 ticks, the latest first, ties as they stood: counted, not compared */
function taskRebuild5(){ let keep=taskKeep(); if(keep===null){ keep=[]; for(let n=0;n<tSlotN;n++){ const T=tSlots[n]; if(tick-tLastPaid[T]<1000)keep.push(T); } keep.sort((a,b)=>tLastPaid[b]-tLastPaid[a]); }
  if(keep.length>(TASK_NF>>TASK_KEEPSH))keep=keep.slice(0,TASK_NF>>TASK_KEEPSH);""")
# 3. the refill's power by the number of refills missed, worked out once each
r("(tCap[T]-tRes[T])*Math.pow(1-TASK_RATE,d); tResAt[T]=tRefillN; } }","(tCap[T]-tRes[T])*(d<4096?tPow[d]:Math.pow(1-TASK_RATE,d)); tResAt[T]=tRefillN; } }")
r("function tResUp(T){","const tPow=Float64Array.from({length:4096},(_,d)=>Math.pow(1-TASK_RATE,d));   /* #737 */\nfunction tResUp(T){")
# 4. the pending keys: straight to the few that share the first 16 bits
r("function estPendFind(key){ let lo=0, hi=estPK.length-1; while","let estPX=null, estPXof=null; function estPendFind(key){ if(estPXof!==estPK){ estPXof=estPK; estPX=new Int32Array(65537); for(let i=0;i<estPK.length;i++)estPX[(estPK[i]>>>16)+1]++; for(let b=0;b<65536;b++)estPX[b+1]+=estPX[b]; } const b=(key>>>16)&65535; let lo=estPX[b], hi=estPX[b+1]-1; while")
open(sys.argv[2],'w').write(s)
