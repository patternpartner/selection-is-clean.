#!/bin/bash
# bash run.sh "11 12 .." : three arms a seed, two at a time on cores 2,3
cd /home/user/selection-is-clean./lab/port/bench; for s in $1; do for f in 0 1 2; do echo "$s $f"; done; done | xargs -P 2 -L 1 bash -c 'o=../out-792/u$0-$1.txt; [ $(wc -l < $o 2>/dev/null || echo 0) -ge 18 ] || taskset -c 2,3 ./bench-foresee SEED=$0 SEQ=18 AHEAD=2 TO=600 CAP=8000 FRESH=$1 > $o'
