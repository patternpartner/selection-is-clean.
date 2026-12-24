#!/bin/bash
# #691: each arm against its common ancestors, and face to face, in BOTH arms' engines, then at 264 equal steps. meet.sh DIR  (skips finished runs)
D=$1; O=lab/port/out-691; export NP=4; N=${2:-L3}
for h in A B; do INDEX=$PWD/$O/x-$h.html bash lab/port/out-681/earn.sh $D f691A-$N f691B-$N g$N-face$h; done
for h in A B; do for a in B A; do INDEX=$PWD/$O/x-$h.html bash lab/port/out-681/earn.sh $D f679-B f691$a-$N g$N-anc$a-in$h; done; done
for a in B A; do INDEX=$PWD/lab/port/out-686/x-264.html bash lab/port/out-681/earn.sh $D f679-B f691$a-$N g$N-anc$a-264; done
