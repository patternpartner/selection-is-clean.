# #908: one record per function in place of a dozen arrays. python3 pack.py engine.html out.html
import re,sys
s=open(sys.argv[1]).read(); n0=len(s)
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]); s=s.replace(a,b)
F8=['tRes','tCap','tE']; I4=['tResAt','tN','tLastPaid','tBW']; H2=['tNW']; U1=['TASK_SZ','oC','oM','tSeen']
# 1. definitions, each once
rep("const TASK_SZ=(TASK_IN===5)?new Uint8Array(TASK_NF):TASK_SZ4;","""/* #908: WHAT IS KNOWN OF A FUNCTION LIES SIDE BY SIDE. A payment reads and writes a dozen numbers of one function at a random place of the table; as a dozen arrays that was a dozen cache misses,
   and up to three more for each of the four words it was built on. One record of 48 bytes a function (as many as the arrays took): three doubles, four words, one half, four bytes, and tGen.
   The names are views on one buffer: a field of function T is tRes[T*6], tN[T*12], tNW[T*24], TASK_SZ[T*48]. NEVER fill() one of them: they share their bytes (tRec is the whole). */
const tRecB=new ArrayBuffer(TASKS_ON?TASK_NF*48:0), tRec=new Uint8Array(tRecB);
const TASK_SZ=TASKS_ON?new Uint8Array(tRecB,42):null;""")
rep("const tCap=TASKS_ON?new Float64Array(TASK_NF):null, tRes=TASKS_ON?new Float64Array(TASK_NF):null;","const tCap=TASKS_ON?new Float64Array(tRecB,8):null, tRes=TASKS_ON?new Float64Array(tRecB,0):null;")
rep("tResAt=TASK_LAZYR?new Int32Array(TASK_NF):null;","tResAt=TASK_LAZYR?new Int32Array(tRecB,24):null;")
rep("const tE=TASKS_ON?new Float64Array(TASK_NF):null, tN=TASKS_ON?new Uint32Array(TASK_NF):null;","const tE=TASKS_ON?new Float64Array(tRecB,16):null, tN=TASKS_ON?new Uint32Array(tRecB,28):null;")
rep("const tSeen=TASKS_ON?new Uint8Array(TASK_NF):null;","const tSeen=TASKS_ON?new Uint8Array(tRecB,45):null, tGen=TASKS_ON?new Uint16Array(tRecB,46):null; let seenGen=1;   /* #908: tGen[T*24]===seenGen: this function is in the lifetime set's current generation, so asking again changes nothing */\n")
rep("const tBW=(TASKS_ON&&TASK_IN===5)?new Int32Array(TASK_NF):null, tNW=(TASKS_ON&&TASK_IN===5)?new Uint16Array(TASK_NF):null;","const tBW=(TASKS_ON&&TASK_IN===5)?new Int32Array(tRecB,36):null, tNW=(TASKS_ON&&TASK_IN===5)?new Uint16Array(tRecB,40):null;")
rep("const tLastPaid=(TASK_IN===5)?new Int32Array(TASK_NF):null;","const tLastPaid=(TASK_IN===5)?new Int32Array(tRecB,32):null;")
rep("const oC=TASK_OPEN?new Uint8Array(TASK_NF):null;","const oC=TASK_OPEN?new Uint8Array(tRecB,43):null;")
rep("const oM=TASK_OPEN?new Uint8Array(TASK_NF):null;","const oM=TASK_OPEN?new Uint8Array(tRecB,44):null;")
# 2. whole-array uses
rep("for(let T=0;T<TASK_NF;T++)tCap[T]=TASK_CAP*TASK_SZ4[T]; tRes.set(tCap); }","for(let T=0;T<TASK_NF;T++){ TASK_SZ[T]=TASK_SZ4[T]; tCap[T]=TASK_CAP*TASK_SZ4[T]; tRes[T]=tCap[T]; } }")
rep("tBW.fill(0); tNW.fill(0); tKey.fill(0); TASK_SZ.fill(0); tCap.fill(0); tRes.fill(0); tE.fill(0); tN.fill(0); tSeen.fill(0); tLastPaid.fill(0); tSlotN=0; if(TASK_OPEN){ oM.fill(0); oC.fill(0); }","tRec.fill(0); tKey.fill(0); tSlotN=0;")
# 3. every element
K={**{a:6 for a in F8},**{a:12 for a in I4},**{a:24 for a in H2},**{a:48 for a in U1}}
pat=re.compile(r'(?<![\w$.])('+'|'.join(K)+r')\[')
def conv(t):
    o=[]; i=0; c=0
    while True:
        m=pat.search(t,i)
        if not m: o.append(t[i:]); break
        o.append(t[i:m.end()]); d=1; j=m.end()
        while d: d+={'[':1,']':-1}.get(t[j],0); j+=1
        e=t[m.end():j-1]; e2=conv(e)[0]; w=K[m.group(1)]
        o.append((e2 if re.fullmatch(r'\w+|\w+\[\w+\]',e) else '('+e2+')')+'*'+str(w)+']'); i=j; c+=1
    return ''.join(o),c
a=s.index("/* #908: WHAT IS KNOWN"); h=s.index("const tRecB=",a)
# comments that speak of a field as tGen[T*24] are before h and stay
t,c=conv(s[h:]); t=t.replace("tGen[T*24]===seenGen: this","tGen[T*24]===seenGen: this"); s=s[:h]+t
# 4. the mark
p="if(seen5Add(key)){ if(tBW[T*12]===0)"; assert s.count(p)==2
s=s.replace(p,"if(tGen[T*24]!==seenGen&&seen5Add(key)){ tGen[T*24]=seenGen; if(tBW[T*12]===0)")
q="tEv.paid++; iPay[i]++; if(_gl)tEv.glowPaid"; assert s.count(q)==2
s=s.replace(q,"tGen[T*24]=seenGen; "+q)
rep("function seen5Rotate(){ tSet5Old=tSet5;","function seen5Rotate(){ seenGen=seenGen>=65535?1:seenGen+1; tSet5Old=tSet5;")
open(sys.argv[2],'w').write(s); print('elements',c,'bytes',n0,len(s))
# 5. one search of the table an output, not two
s=open(sys.argv[2]).read()
rep("function taskFind5(F){ if(F===0||F===0xFFFFFFFF)return -1;","let tFE=-1;   /* #908: where the last search that found nothing ended (an empty place), so that putting the function in does not search again */\nfunction taskFind5(F){ tFE=-1; if(F===0||F===0xFFFFFFFF)return -1;")
rep("const k=tKey[h]; if(k===F)return h; if(k===0)return -1; } return -1; }\n","const k=tKey[h]; if(k===F)return h; if(k===0){ tFE=h; return -1; } } return -1; }\n",s.count("const k=tKey[h]; if(k===F)return h; if(k===0)return -1; } return -1; }\n"))
rep("function oSlot(key,m){ let h=Math.imul(key,2654435761)>>>TASK_NFS;","function oSlot(key,m,h0=-1){ let h=h0>=0?h0:Math.imul(key,2654435761)>>>TASK_NFS;")
p="seen5Has(key))groundNew(i,key,m,WD,e); return; } const T=oSlot(key,m);"; rep(p,p.replace("oSlot(key,m)","_f>=0?_f:oSlot(key,m,_fe)"))
p="tLastK[i]=key!==0?taskFind5(key):-1;"; rep(p,"const _f=key!==0?taskFind5(key):-1, _fe=tFE; tLastK[i]=_f;")
open(sys.argv[2],'w').write(s)
