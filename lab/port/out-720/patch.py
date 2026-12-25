# #720: a region's list of asks four times as long (512 -> 2,048 places). python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("ASK_M=512,","ASK_M=Math.max(64,(__tk('__TASK_ASKLIST',2048)|0)&~31),   /* #720: half the places are for asks nobody meets yet, the rest are all a creature can be good at: 512 was a ceiling on the organism */")
r("ASK_FW=16,","ASK_FW=ASK_M>>5,")
r("if(w.length!==(deal?ASK_M*8:askW.length))return;","const om=A.on.length/(deal?1:ASK_RG); if(w.length!==A.on.length*8||om!==(om|0)||om>ASK_M)return;")
r("if(!deal){ askW.set(w); for(let k=0;k<ASK_MM;k++){ askL[k]=A.l[k]|0; askOn[k]=A.on[k]|0; askMast[k]=A.m[k]|0; }",
  "if(!deal){ askOn.fill(0); for(let g=0;g<ASK_RG;g++)for(let k=0;k<om;k++){ const K=g*ASK_M+k, q=g*om+k; askW.set(w.subarray(q*8,q*8+8),K*8); askL[K]=A.l[q]|0; askOn[K]=A.on[q]|0; askMast[K]=A.m[q]|0; }   /* a shorter list from an older save opens into the front of this one */")
r("else { askOn.fill(0); for(let k=0;k<ASK_M;k++) if(A.on[k]){","else { askOn.fill(0); for(let k=0;k<om;k++) if(A.on[k]){")
open(sys.argv[2],'w').write(s)
