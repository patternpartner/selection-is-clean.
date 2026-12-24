#!/bin/bash
# one leg, then a copy of both profiles read for what the creatures can do.   bash legs.sh LEG
cd /home/user/selection-is-clean. || exit 1; export O=${O:-lab/port/out-702} F=${F:-/home/user/f702-}
[ "$1" = 0 ] || bash lab/port/out-702/fleg.sh $1
for ARM in A B; do C=${F}snap/$ARM-L$1; [ -e $C-u1.json ] || { mkdir -p ${F}snap; cp -a ${F}$ARM/prof $C-prof; PROFILE=$C-prof PORT=8971 OUT=$C unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $C.log 2>&1; }; done
node lab/port/out-701/asks-read.js ${F}snap/[AB]-L$1-*.json | tee $O/asks-leg$1.txt; D=$O node lab/port/out-701/an.js | cut -c1-110
