#!/bin/bash
# #821 (measuring session): the per-leg reads of N6.  bash lab/port/out-720/N6/leg-read.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; D=lab/port/out-720/N6; H=/home/user/n720
S="$H/A-L$L-collective.json $H/A-L$L-u0.json $H/A-L$L-u1.json $H/B-L$L-collective.json $H/B-L$L-u0.json $H/B-L$L-u1.json"
NEAR=3800 nice -n 19 node lab/port/out-717/N5/chance.js $S > $D/chance-leg$L.txt; REF=/home/user/n717 nice -n 19 node $D/fixed.js $S > $D/fixed-leg$L.txt; python3 $D/grow.py > $D/grow.txt
grep "^ *$L " $D/grow.txt; python3 - $D/chance-leg$L.txt $D/fixed-leg$L.txt <<'PY'
import re,sys
def r(f,pat):
    a=[];b=[]
    for l in open(f):
        m=re.search(pat,l)
        if m: (a if l.startswith('A-') else b).append([float(x) for x in m.groups()])
    return [sum(x[i] for x in b)/sum(x[i] for x in a) for i in range(len(a[0]))]
print('listfree>2 B/A %.2f grade %.2f'%tuple(r(sys.argv[1],r'LISTFREE>2 (\d+) grade (\d+)')))
print('fixed-list B/A %.2f less chance %.2f'%tuple(r(sys.argv[2],r'FIXED-LIST held ([\d.]+) less chance ([\d.]+)')))
PY
echo "creatures: $(grep -o 'creatures [0-9]*' $D/chance-leg$L.txt | cut -d' ' -f2 | tr '\n' ' ') | $(grep -o 'near cap [0-9.]*%' $D/chance-leg$L.txt | sort -u | tr '\n' ' ')"
