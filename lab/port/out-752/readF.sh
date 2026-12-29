#!/bin/bash
# #752: the one reading, after leg 5.  bash readF.sh F29|F30   finished parts are kept; run it again until decide.txt is there. Not beside a field.
cd /home/user/selection-is-clean. || exit 1; F=$1; X=lab/port/out-752; O=$X/$F; H=/home/user/f752/$F; export X O H; export -n TASKS
[ -s $O/size.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
if [ ! -s $O/cost.txt ]; then for u in collective u0 u1; do for a in A B; do (TASKS=1 TASK_N0=8 TASK_NMAX=8 F=$H/$a-L5-$u.json INDEX=$X/x$a.html TICKS=250 node lab/port/ask-cost.js > $O/c-$a-$u.txt) & done; wait; done; for a in A B; do for u in collective u0 u1; do echo "$a $(cat $O/c-$a-$u.txt)"; done; done > $O/cost.txt; rm -f $O/c-?-*.txt; fi
rd(){ f=$1; w=walls; [ "${f:0:1}" = B ] && w=kin; [ -s $O/r-$f.json ] || { bash $X/readk.sh $F-$f $H/$f.json $w; cp /home/user/evo/rd/$F-$f.json $O/r-$f.json; }; }; export -f rd; export F
(cd $H; ls S-L0-*.json [AB]-L5-*.json 2>/dev/null) | sed 's/.json$//' | xargs -P3 -I{} bash -c 'rd {}'
[ -s $O/lines.txt ] || { for u in collective u0 u1; do bash $X/readl.sh $H/B-L3-$u.json $H/B-L5-$u.json kin & bash $X/readl.sh $H/A-L3-$u.json $H/A-L5-$u.json walls & wait; done; } > $O/lines.txt
python3 $X/decide.py $O | tee $O/decide.txt
