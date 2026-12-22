#!/bin/bash
# #658 DECISION SET (fresh default fields): ONE ARM ONE LEG per launch, ALONE on all four cores, chained per arm (each launch
# reloads the field that arm's last leg left). bash lab/port/out-658/fset.sh <pair> <A|B> <leg>; order A1 B1 B2 A2 A3 B3 B4 A4
cd /home/user/selection-is-clean. || exit 1
P=$1; ARM=$2; L=$3; O=lab/port/out-658/set$P; mkdir -p $O; [ -e $O/$ARM-leg$L.done ] && { echo "$ARM leg $L done"; exit 0; }
uname -r > $O/$ARM-leg$L.host; lscpu | grep -i "model name" >> $O/$ARM-leg$L.host
PT=$([ $ARM = A ] && echo 8981 || echo 8982)
env ENGINE=lab/port/out-656/x-$ARM.html UNION=bits PORT=$PT PROFILE=/home/user/f658s-$P-$ARM/prof CHAIN=$O/$ARM.chain.json JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1
echo done > $O/$ARM-leg$L.done
