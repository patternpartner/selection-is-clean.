import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("  if(evoDead&&alive>=genome.extinctionThresh&&TASKS_ON&&(__tk('__PHOENIX_KILL',0)|0)===0){","""  /* #797: AND OF THE OTHER NUMBER. How few living count as an extinction is a gene too, and it walks like the rest: aged by weeks (lab/port/age-test.js) it stood at 2,910 in one world of eight, and a full world of 1,746 was called extinct
     and wiped. Where creatures do tasks it is read as never above 20, the most it was ever meant to be; the gene itself goes where it likes. PHOENIX_KILL=1 restores this too. */
  const mercy=TASKS_ON&&(__tk('__PHOENIX_KILL',0)|0)===0, few=mercy?Math.min(genome.extinctionThresh,20):genome.extinctionThresh;
  if(evoDead&&alive>=few&&mercy){""")
r("  if((alive<genome.extinctionThresh||evoDead)&&tick>500){","  if((alive<few||evoDead)&&tick>500){")
open(p,'w').write(s)
