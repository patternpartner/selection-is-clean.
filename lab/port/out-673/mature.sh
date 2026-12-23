#!/bin/bash
# #673 mature: restarts of the 12-input field /home/user/sw601/prof, alone, 1,300 s. mature.sh <M-intact|M-ground|M-deaf>
# x-gdeaf.html = x-deaf.html with the ground off by default. The restored ground of a deaf universe is dropped with the switch.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-673; R=$1; [ -e $O/$R.done ] && exit 0
case $R in M-intact) E=engine.html;; M-ground) E=$O/x-deaf.html;; M-deaf) E=$O/x-gdeaf.html;; esac
rm -rf /home/user/m673 && mkdir -p /home/user/m673 && cp -r /home/user/sw601/prof /home/user/m673/prof
uname -r > $O/$R.host; env ENGINE=$E UNION=bits PORT=8962 PROFILE=/home/user/m673/prof SECS=1300 EVERY=60 OUT=$O/$R.jsonl timeout 1650 node lab/port/field-rate.js > $O/$R.log 2>&1
echo done > $O/$R.done; rm -rf /home/user/m673
