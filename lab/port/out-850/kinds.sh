#!/bin/bash
# #850's deferred kinds readings on the #776 reader (ask-kinds.js from main; prints 'wrong', must be 0), own lists, KEYS written, one universe at a time; finished parts kept. bash kinds.sh "L56-u0 L56-u1 ..."
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-850; D=$O/kinds; E=/home/user/w850/engine.html; H=/home/user/n850/saves; T=/tmp/claude-0/s/960616844022/scratchpad; mkdir -p $D /home/user/n850/keys; export TASKS=1 TASK_N0=8 TASK_NMAX=8
for s in $1; do [ -s $D/$s.json ] && continue; t0=$(date +%s)
 KEYS=/home/user/n850/keys/$s.keys.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/k$s- PATCH=/home/user/w850/lab/port/ask-kinds.js timeout ${KT:-1700} node --max-old-space-size=8000 /home/user/w850/lab/port/ask-sim.js $E $H/$s.json 2>$D/$s.err | grep '^{' > $D/$s.tmp && [ -s $D/$s.tmp ] && mv $D/$s.tmp $D/$s.json; rm -f $T/k$s-*
 echo "$s $(( $(date +%s)-t0 )) s" >> $O/timing.txt; done
for s in $1; do [ -s $D/$s.json ] && python3 -c "import json,sys; j=json.load(open(sys.argv[1])); print(sys.argv[2],{k:j.get(k) for k in ('kindsNew','strict','held','common','eighth','wrong','alive')})" $D/$s.json $s; done
