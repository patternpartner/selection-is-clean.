# #770: A SAVE THAT FAILS MUST NOT DELETE THE ONE BEFORE IT.   python3 keep.py engine.html OUT.html sim.worker.js OUT.js
# The engine writes the genome, then encodes the population; what the encoding threw was swallowed, the worker's microtask then posted the genome as one that stands alone, and the page (rightly, for an extinction) deleted the stored pair.
import sys
def ed(p,q,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
    open(q,'w').write(s)
ed(sys.argv[1],sys.argv[2],[("fired('pop.saved'); }catch(_){} }","fired('pop.saved'); }catch(_){ try{ __popHook(null,String(_&&_.message||_)); }catch(_2){} } }   /* #770: a save that failed says so; the last one stored stands */")])
ed(sys.argv[3],sys.argv[4],[
 ("'try{__popHook=function(s){if(__inst.halted)return;try{if(__inst.popEnc)","'try{__popHook=function(s,e){if(__inst.halted)return;if(s===null){__inst.popFail=(__inst.popFail|0)+1;__inst.popErr=String(e).slice(0,120);__inst.recOut=null;__inst.genomeFlush(true);return;}try{if(__inst.popEnc)"),
 ("busy:__inst.popBusy?1:0,","busy:__inst.popBusy?1:0,fail:__inst.popFail|0,ferr:__inst.popErr,"),
])
