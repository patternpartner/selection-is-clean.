#!/bin/bash
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-708; H=/home/user/f708; T=$H/live; mkdir -p $T $H/1 $H/2; [ -e $O/speed.done ] && exit 0
for a in 1 2; do [ -e $H/$a/prof ] || cp -a /home/user/f707/B/prof $H/$a/prof; done; E1=engine.html E2=$O/x-view.html C1=0,1 C2=2,3
for a in 1 2; do eval E=\$E$a C=\$C$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/speed-$a.jsonl timeout 1600 node lab/port/field-rate.js > $T/speed-$a.log 2>&1 &
done; wait; cp $T/speed-?.jsonl $T/speed-?.log $O/; echo done > $O/speed.done
