#!/bin/bash
cd /home/user/selection-is-clean. || exit 1
for s in A1 B1 B2 A2 A3 B3; do a=${s:0:1}; l=${s:1}; [ -e lab/port/out-660/$a-leg$l.done ] && continue; echo "launch $a leg $l"; bash lab/port/out-660/leg.sh $a $l; exit 0; done; echo complete
