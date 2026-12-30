#!/bin/bash
# #753: a page's running memory, two engines of one world from one saved profile, side by side.  bash page.sh OUT PROFILE a.html b.html [SECS]
cd /home/user/selection-is-clean.; O=lab/port/out-753/$1; H=/home/user/evo/pg; S=${5:-1200}; rm -rf $H; mkdir -p $H; cp -a $2 $H/A; cp -a $2 $H/B; rm -f $H/?/Singleton* $O.mem
k=0; for x in $3 $4; do [ $k = 0 ] && a=A C=0,1 || a=B C=2,3; k=1; taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$x UNION=bits PORT=8971 PROFILE=$H/$a HASH='#long' DEVMEM=4 JANK=1 SECS=$S EVERY=60 OUT=$H/$a.jsonl timeout 1600 node lab/port/field-rate.js > $H/$a.log 2>&1 & done
bash lab/port/out-734/mem2.sh $O.mem $((S-60)) & wait
awk 'NF==4{h[$2]=$4; if($1>240){s[$2]+=$3;n[$2]++; if(!m[$2]||$3<m[$2])m[$2]=$3; if($3>x[$2])x[$2]=$3}} END{for(k in h)print k,"high water",h[k],"| after 4 min: mean",int(s[k]/n[k]),"lowest",m[k],"highest",x[k]}' $O.mem; for a in A B; do tail -1 $H/$a.jsonl | grep -o '"K":[^,]*\|"threw":[^,]*' | tr '\n' ' '; done; rm -rf $H
