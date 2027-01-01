import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("""  const evoDead=genome.mutationRate<=0;
  if((alive""","""  const evoDead=genome.mutationRate<=0;
  /* #796: NOBODY DIES OF A NUMBER. The germline's mutation rate is a gene without bounds (#148, and it stays so); when its walk touched zero
     the whole world was wiped to renew it. That was right when nothing could change any more without it. In a world of tasks creatures go on
     changing by their own copying errors, and #784's u1 lost 1,632 living creatures and hours of their skills in one tick to it (#711 and
     #811 had asked why such worlds died). The rate is renewed as before and the living live. PHOENIX_KILL=1 restores. */
  if(evoDead&&alive>=genome.extinctionThresh&&TASKS_ON&&(__tk('__PHOENIX_KILL',0)|0)===0){ const was=genome.mutationRate; genome.mutationRate=0.01+Math.random()*0.05; recordEvent('renewed',{alive,was:+was.toFixed(4),mut:+genome.mutationRate.toFixed(3)}); fired('phoenix.renewed'); return false; }
  if((alive""")
r("""    genome.currentStableStreak=0;
    saveGenome();
    return true;""","""    genome.currentStableStreak=0;
    saveGenome();
    /* #796: and the reborn world is stored with what came through (its record, its ground, its organisms' germline) in the same turn, in place of the genome written above: that one stood alone, so the page
       deleted the stored world and its spare, and it still held the rate that had killed (a reload died of it again 500 ticks later) */
    try{persistOnly();}catch(e){}
    return true;""")
open(p,'w').write(s)
