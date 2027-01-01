#!/bin/bash
# bash run.sh PREFIX "SEEDS" "arm .." : an arm is FRESH:KEEP, two at a time on cores 2,3
cd /home/user/selection-is-clean./lab/port/bench; for s in $2; do for a in $3; do echo "$1 $s $a"; done; done | xargs -P 2 -L 1 bash -c 'o=../out-793/$0$1-$2.txt; [ $(wc -l < $o 2>/dev/null || echo 0) -ge 18 ] || taskset -c 2,3 ./bench-foresee SEED=$1 SEQ=18 AHEAD=2 TO=600 CAP=8000 FRESH=${2%:*} KEEP=${2#*:} > $o'
