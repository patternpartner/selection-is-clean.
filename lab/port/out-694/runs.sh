#!/bin/bash
# six seeds, two arms, four at a time; keeps finished ones
O=lab/port/out-694; for s in 11 12 13 14 15 16; do for h in 0 0.5; do echo "$s $h"; done; done | xargs -P 4 -L 1 bash -c 'f='$O'/m2-$0-$1.txt; grep -q seconds $f 2>/dev/null || SEED=$0 HOF=$1 P=200 GENS=${GENS:-400} DUMP=/tmp/m2-$0-$1.json timeout 280 node '$O'/model2.js > $f'
grep -h -A1 P2 $O/m2-*-0.txt $O/m2-*-0.5.txt | grep -v "^--" | cut -c1-200
