#!/bin/bash
# #734's second set: the page only (PREREG.md, "Second set").  bash run24c.sh K     K=0: the old B (xB) beside A, the ruler's own check; K=1,2,3: xC beside A
cd /home/user/selection-is-clean. || exit 1; K=$1; X=lab/port/out-734; O=${OX:-$X/F24c}; mkdir -p $O; [ -e $O/r$K.done ] && exit 0; B=${BX:-$X/xC.html}; [ $K = 0 ] && B=$X/xB.html; [ $((K%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
H=${H:-/home/user/f734}; W=$H/cost; mkdir -p $W; rm -rf $W/A $W/B; for a in A B; do mkdir -p $W/$a; cp -a $H/$a/prof $W/$a/prof; done; echo "A $CA B $CB" > $O/r$K.txt
for a in A B; do eval C=\$C$a; E=$X/xA.html; [ $a = B ] && E=$B
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$W/$a/prof HASH='#long' DEVMEM=4 JANK=1 SECS=360 EVERY=60 OUT=$W/$a-r$K.jsonl timeout 700 node lab/port/field-rate.js > $W/$a-r$K.log 2>&1 &
done; bash $X/mem2.sh $O/r$K.txt 420 & wait; cp $W/?-r$K.jsonl $O/; echo done > $O/r$K.done
python3 - $O/r$K.txt <<'P'
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); c={h[1]:'A',h[3]:'B'}; pk={'A':0,'B':0}; st={'A':[],'B':[]}
for l in L[1:]:
    w=l.split()
    if len(w)<4: continue
    a=c.get(w[1]); 
    if a is None: continue
    pk[a]=max(pk[a],int(w[3]))
    if int(w[0])>180: st[a].append(int(w[2]))
m=lambda v:sorted(v)[len(v)//2] if v else 0
print(sys.argv[1],'peak A',pk['A'],'B',pk['B'],'over',pk['B']-pk['A'],'| after 3 minutes, median A',m(st['A']),'B',m(st['B']),'over',m(st['B'])-m(st['A']))
P
