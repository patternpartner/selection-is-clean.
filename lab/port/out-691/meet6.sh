#!/bin/bash
# #691 at leg 6: face to face in both engines, then what each arm gained since leg 3 (its own engine, and 264 equal steps). meet6.sh DIR
D=$1; O=lab/port/out-691; export NP=4
for h in A B; do INDEX=$PWD/$O/x-$h.html bash lab/port/out-681/earn.sh $D f691A-L6 f691B-L6 gL6-face$h; done
for a in B A; do INDEX=$PWD/lab/port/out-686/x-264.html bash lab/port/out-681/earn.sh $D f691$a-L3 f691$a-L6 gL6-step$a-264; done
for a in B A; do INDEX=$PWD/$O/x-A.html bash lab/port/out-681/earn.sh $D f691$a-L3 f691$a-L6 gL6-step$a-inA; done
