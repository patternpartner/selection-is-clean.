#!/bin/bash
# ticks of one saved field under two engines, A B B A, each from a fresh copy, cores 2,3:  bash cost.sh SECS
cd /home/user/selection-is-clean.; S=/tmp/claude-0/s/325846013040/scratchpad; O=lab/port/out-791
for r in base.1 f2.1 f2.2 base.2; do v=${r%.*}; rm -rf "$S/shc"; cp -a "$S/shp" "$S/shc"; rm -f $S/cost-$r.jsonl
 taskset -c 2,3 unshare -n python3 lab/port/own-net.py env ENGINE=$O/$v.html UNION=bits PORT=8971 PROFILE=$S/shc HASH='#long' SECS=$1 EVERY=60 OUT=$S/cost-$r.jsonl timeout 500 node lab/port/field-rate.js > $S/cost-$r.log 2>&1
 python3 - $S/cost-$r.jsonl $r <<'P' | tee -a $O/cost.txt
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; J=[j for j in J if j.get('slots')]; print(sys.argv[2],'K',J[-1]['K']-J[0]['K'],'over',J[-1].get('t',0),J[0].get('t',0),'by universe',{b[0]:b[1]-a[1] for a,b in zip(J[0]['slots'],J[-1]['slots'])},'alive',[b[2] for b in J[-1]['slots']],'threw',max(j.get('threw',0) for j in J))
P
done
