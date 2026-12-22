#!/bin/bash
# runs the next undone launch of the #658 set (pairs 1-3, order A1 B1 B2 A2 A3 B3 B4 A4), one launch per call
cd /home/user/selection-is-clean. || exit 1
for P in 2 3 4; do for s in A1 B1 B2 A2 A3 B3 B4 A4; do a=${s:0:1}; l=${s:1}
  [ -e lab/port/out-658/set$P/$a-leg$l.done ] && continue
  echo "launch pair $P $a leg $l"; bash lab/port/out-658/fset.sh $P $a $l; (cd lab/port/out-658/set$P && node ../fan.js | sed 's/ alive.*//'); exit 0
done; done; echo "set complete"
