#!/bin/bash
# #774: the one reading of a pair, after leg 3, never beside a field.  bash read.sh F34|F35 [MAXMIN]   finished parts are kept: run it again until decide.txt is there
cd /home/user/selection-is-clean. || exit 1; X=lab/port/out-774; O=$X/$1 H=/home/user/f774/$1; L=$H/lists; mkdir -p $L $H/t; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O H X L
[ -s $O/size.txt ] || for f in $H/[AB]-L3-*.json; do echo "$(basename $f .json) $(gzip -c $f | wc -c)"; done > $O/size.txt
en(){ case $1 in B*) echo $X/xB.html;; *) echo $X/xA.html;; esac; }; export -f en
ls1(){ [ -s $L/$1.json ] || { DUMP=$L/$1.tmp LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/l$1- PATCH=lab/port/ask-lists.js node --max-old-space-size=5000 lab/port/ask-sim.js $(en $1) $H/$1.json >/dev/null 2>$H/t/l$1.err && mv $L/$1.tmp $L/$1.json; }; }; export -f ls1
rd(){ u=${1##*-}; UL=; case $1 in S*) ;; *) UL=$L/A-L3-$u.json,$L/B-L3-$u.json;; esac; [ -s $O/r-$1.json ] || { ULIST=$UL REFL=$L/S-L0-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=6500 lab/port/ask-sim.js $X/xB.html $H/$1.json 2>$H/t/k$1.err | grep '^{' > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; }; }; export -f rd
nd(){ [ -s $O/n-$1.txt ] || { M=16 KN=1 LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/n$1- PATCH=lab/port/out-773/needs.js timeout 1500 node --max-old-space-size=5000 lab/port/ask-sim.js $(en $1) $H/$1.json 2>$H/t/n$1.err | grep '"set"' > $O/n-$1.tmp; [ -s $O/n-$1.tmp ] && mv $O/n-$1.tmp $O/n-$1.txt; }; }; export -f nd
N=$(ls $H/S-L0-*.json $H/[AB]-L3-*.json | xargs -n1 basename -s .json); case ${2:-kinds} in
 kinds) echo "$N" | xargs -P3 -I{} bash -c 'ls1 {}'; echo "$N" | xargs -P2 -I{} bash -c 'rd {}';;
 needs) echo "$N" | grep -v S- | xargs -P4 -I{} bash -c 'nd {}';; esac
ls $O; [ $(ls $O/r-*.json | wc -l) = 9 ] && python3 $X/decide.py | tee $O/decide.txt
