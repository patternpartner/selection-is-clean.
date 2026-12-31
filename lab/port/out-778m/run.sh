#!/bin/bash
# The engine session's #778 kindcount.py (1/Simpson of kinds of organism, save row column 20) over every kept save of G and of #847b, one universe at a time in order of age. bash run.sh
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-778m; git fetch -q origin ccr-76b4b7a2-gbbb1l && git show FETCH_HEAD:lab/port/out-778/kindcount.py > $O/kindcount.py || exit 1
for F in G:/home/user/n753/saves C:/home/user/n847/saves; do n=${F%%:*}; d=${F#*:}; for u in collective u0 u1; do
  ls $d/L*-$u.json 2>/dev/null | sort -t L -k2 -n | sed 's#.*/L\([0-9]*\)-.*#\1 &#' | sort -n | cut -d' ' -f2 > $O/files.txt
  echo "== $n $u"; timeout 1200 python3 $O/kindcount.py $(cat $O/files.txt) 2>&1; done; done > $O/out.txt; cat $O/out.txt
