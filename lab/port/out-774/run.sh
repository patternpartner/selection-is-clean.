#!/bin/bash
# #774 field pairs (PREREG.md).  bash lab/port/out-774/run.sh F34|F35 LEG    both arms start from one saved field; nothing is removed, each reading is taken from a new copy
cd /home/user/selection-is-clean. || exit 1; F=$1 L=$2; X=lab/port/out-774; O=$X/$F; H=/home/user/f774/$F; T=$H/live; mkdir -p $O $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
pull(){ mkdir -p $H/x-$2; cp -a $1/. $H/x-$2/; PROFILE=$H/x-$2 PORT=8971 OUT=$H/$2 unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x-$2.log 2>&1; }
if [ $L = 1 ] && [ ! -d $H/A/prof ]; then SRC=/home/user/h767/prof; case $F in F35|F37) SRC=/home/user/f763/F32/B/prof;; F36) SRC=/home/user/f763/F31/B/prof;; esac;  for a in A B; do cp -a $SRC $H/$a/prof; done; pull $SRC S-L0; fi
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$X/$(case $F$a in F3[67]A) echo xD;; F3[67]B) echo xC;; *) echo x$a;; esac).html UNION=bits PORT=8971 PROFILE=$P/prof HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; [ $L = 3 ] && { bash lab/port/out-734/mem2.sh $O/mem.txt 1200 & }; wait
[ $L = 3 ] && for a in A B; do pull $H/$a/prof $a-L3; done
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done; for a in A B; do tail -1 $O/$a-leg$L.jsonl | cut -c1-300; done
