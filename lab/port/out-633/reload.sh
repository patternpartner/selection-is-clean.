#!/bin/bash
# #633: the rollback measured directly. From a copy of m1's end state, run SECS with one reload at RELOAD_AT under engine arm A (as
# shipped) or B (the clock gate from the boot's first tick); read each universe's boot T after the reload against its T before it.
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e633
O=lab/port/out-633; R=${R:?}; ARM=${ARM:?}; P=/home/user/mr633-$R
rm -rf $P && mkdir -p $P && cp -r /home/user/mr633-m1/prof $P/prof; (lscpu | grep 'Model name'; uname -r) > $O/$R.host
UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$SP/x-$ARM.html RELOAD_AT=${RELOAD_AT:-600} SECS=${SECS:-900} EVERY=30 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
rm -rf $P; echo done > $O/$R.done
