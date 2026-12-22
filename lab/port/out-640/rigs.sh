#!/bin/bash
cd /home/user/selection-is-clean.; O=lab/port/out-640
for t in open-save-test pop-test slot-test hardkill-test; do [ -e $O/rig-$t.done ] && continue
  f=$(ls lab/port/$t.js $t.js 2>/dev/null | head -1); echo "== $t ($f)"; timeout 1500 node $f > $O/rig-$t.txt 2>&1; echo "exit $?" >> $O/rig-$t.txt; tail -3 $O/rig-$t.txt; echo done > $O/rig-$t.done; exit 0; done; echo ALLDONE
