#!/bin/bash
# #671 reads: the building ruler in a mature 12-input field (copy of /home/user/sw601/prof) and a fresh desktop field, alone, one each.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-671; R=$1
[ -e $O/$R.done ] && { echo "$R done"; exit 0; }
uname -r > $O/$R.host; lscpu | grep -i "model name" >> $O/$R.host
case $R in
 mature) rm -rf /home/user/m671 && mkdir -p /home/user/m671 && cp -r /home/user/sw601/prof /home/user/m671/prof
   env ENGINE=$O/x-bp.html UNION=bits PORT=8962 PROFILE=/home/user/m671/prof SECS=1300 EVERY=60 OUT=$O/$R.jsonl timeout 1650 node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf /home/user/m671;;
 fresh) env ENGINE=$O/x-bp.html UNION=bits SECS=1300 EVERY=60 OUT=$O/$R.jsonl timeout 1650 node lab/port/field-rate.js > $O/$R.log 2>&1;;
esac
echo done > $O/$R.done
