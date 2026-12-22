#!/bin/bash
# #630 stage 2: ONE LEG of a long pair, both arms side by side, chained (each arm its own port, profile and chain). PAIR=L1|L2
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e630; O=lab/port/out-630
P=${PAIR:?}; H=$( (lscpu | grep 'Model name'; uname -r) | tr '\n' ' ')
N=$(ls $O/$P-A.leg*.done 2>/dev/null | wc -l); L=$((N+1)); [ $L -gt 6 ] && { echo PAIRDONE; exit 0; }
for X in A K; do echo "$H" > $O/$P-$X.leg$L.host; done
PT=8971; [ $P = L2 ] && PT=8973
UNION=bits PORT=$PT PROFILE=$SP/prof-$P-A CHAIN=$SP/$P-A.chain.json ENGINE=$SP/x-A.html SECS=1500 EVERY=60 OUT=$O/$P-A.jsonl node lab/port/field-rate.js > $O/$P-A.leg$L.log 2>&1 & a=$!
UNION=bits PORT=$((PT+1)) PROFILE=$SP/prof-$P-K CHAIN=$SP/$P-K.chain.json ENGINE=$SP/x-K.html SECS=1500 EVERY=60 OUT=$O/$P-K.jsonl node lab/port/field-rate.js > $O/$P-K.leg$L.log 2>&1 & b=$!
( while kill -0 $a 2>/dev/null; do free -m | awk '/Mem:/{print strftime("%H:%M:%S"),$3,$7}' >> $O/$P.leg$L.mem; sleep 60; done ) &
wait $a; wait $b; touch $O/$P-A.leg$L.done $O/$P-K.leg$L.done; echo "leg $L done"
