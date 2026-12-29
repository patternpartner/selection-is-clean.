#!/bin/bash
# N19 line 5 on xE (the build that would ship), as asked 15:29 UTC: (a) ask-cost 250 ticks on each B-L5 save, xA on A-L5 beside it; (b) memtest2.sh twice, cores swapped, from N19's leg-5 field. Finished parts kept.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-747/N19; H=/home/user/n747; export TASKS=1 TASK_N0=8 TASK_NMAX=8
if [ ! -s $O/cost-xE.txt ]; then for u in collective u0 u1; do (F=$H/B-L5-$u.json INDEX=lab/port/out-747/xE.html TICKS=250 node lab/port/ask-cost.js > $O/ce-B-$u.txt) & (F=$H/A-L5-$u.json INDEX=lab/port/out-745/xA.html TICKS=250 node lab/port/ask-cost.js > $O/ce-A-$u.txt) & wait; done
  for a in A B; do for u in collective u0 u1; do echo "$a $u $(cat $O/ce-$a-$u.txt)"; done; done > $O/cost-xE.txt; rm -f $O/ce-?-*.txt; fi
for s in 0 1; do [ -s $O/mt$s/result.txt ] || { mkdir -p $O/mt$s; FIELD=$H bash lab/port/out-747/memtest2.sh $s $O/mt$s 420 | tail -1 > $O/mt$s/result.tmp && mv $O/mt$s/result.tmp $O/mt$s/result.txt; }; done
rm -rf /home/user/f750mt; cat $O/cost-xE.txt $O/mt?/result.txt
