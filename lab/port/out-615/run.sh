#!/bin/bash
# #615: a #long field as a Note 8 draws it (412x915 at DPR 2.625, two cores), the old buffer (#artres=0) then the screen's (default).
cd "$(dirname "$0")/../../.."; O=lab/port/out-615
for arm in old:'#long,artres=0' new:'#long'; do n=${arm%%:*}; h=${arm#*:}; [ -s $O/phase-$n.json ] && continue
  taskset -c 0,1 env DSF=2.625 WARM=120 SECS=180 HASH="$h" OUT=$O/phase-$n.json SHOT=$O/shot-$n.png node lab/port/field-phase.js > $O/phase-$n.log 2>&1
done; touch $O/run.done
