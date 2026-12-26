#!/bin/bash
# #823 (measuring session): field-fpcheck on copies of both N7 profiles after leg L.  bash lab/port/out-722/N7/fp.sh L
cd /home/user/selection-is-clean. || exit 1; L=$1; H=/home/user/n722; O=lab/port/out-722/N7
ls $O/leg$L.done >/dev/null || exit 1; [ "$(ls $H/[AB]-L$L-*.json | wc -l)" = 6 ] || echo "leg $L: saves missing"
for a in A B; do rm -rf $H/fp$a; cp -a $H/$a/prof $H/fp$a; rm -f $H/fp$a/Singleton*; echo "== leg $L $a $(PROFILE=$H/fp$a PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node lab/port/field-fpcheck.js 2>&1 | grep snapshots:)"; done | tee -a $O/fpcheck.txt; rm -rf $H/fpA $H/fpB
