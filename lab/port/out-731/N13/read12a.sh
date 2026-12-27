#!/bin/bash
# #833 (measuring session), part 1 of the leg-12 read: ask-read.js (08eeb601, OWN=0) on the common start and every leg 4-12, four at a time
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n731; O=lab/port/out-731/N13; ls $O/leg12.done >/dev/null || exit 1
{ ls $H/start/B-L12-*.json; for L in 4 5 6 7 8 9 10 11 12; do ls $H/[AB]-L$L-*.json; done; } | OWN=0 REF=$H/start/B-L12- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/trend833.jsonl
echo read12a done $(wc -l < $O/trend833.jsonl)
