#!/bin/bash
# #615 more pairs: phone (#long, 412x915 at DPR 2.625, two cores) new-old then old-new; then the desktop default field (1920x1080, DPR 1, all cores) old, new.
cd "$(dirname "$0")/../../.."; O=lab/port/out-615
run(){ n=$1; h=$2; shift 2; [ -s $O/phase-$n.json ] && return; env "$@" WARM=120 SECS=180 HASH="$h" OUT=$O/phase-$n.json SHOT=$O/shot-$n.png node lab/port/field-phase.js > $O/phase-$n.log 2>&1; }
for p in new2:'#long' old2:'#long,artres=0' old3:'#long,artres=0' new3:'#long'; do n=${p%%:*}; h=${p#*:}; [ -s $O/phase-$n.json ] && continue
  taskset -c 0,1 env DSF=2.625 WARM=120 SECS=180 HASH="$h" OUT=$O/phase-$n.json SHOT=$O/shot-$n.png node lab/port/field-phase.js > $O/phase-$n.log 2>&1; done
run dold '#artres=0' VW=1920 VH=1080 DSF=1
run dnew '' VW=1920 VH=1080 DSF=1
touch $O/run2.done
