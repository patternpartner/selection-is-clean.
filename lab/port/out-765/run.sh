#!/bin/bash
# #765 (PREREG.md): the bare field of a computer, alone on the machine.  bash run.sh A|B LEG    A: #noface (today)  B: no hash, nine on the face  C: no hash, the last row of the face
cd /home/user/selection-is-clean. || exit 1; a=$1 L=$2; O=lab/port/out-765 H=/home/user/f765/$1; mkdir -p $H; [ -e $O/$a-leg$L.done ] && exit 0; [ $a = A ] && X='#noface' || X=''
bash lab/port/out-734/mem2.sh $O/$a-mem$L.txt 1300 &
unshare -n python3 lab/port/own-net.py env UNION=bits PORT=8971 PROFILE=$H/prof HASH="$X" DEVMEM=8 VIEW=1280x800 SECS=1260 EVERY=60 OUT=$H/leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $H/leg$L.log 2>&1
cp $H/leg$L.jsonl $O/$a-leg$L.jsonl; wait; echo done > $O/$a-leg$L.done; tail -2 $O/$a-leg$L.jsonl | cut -c1-300
