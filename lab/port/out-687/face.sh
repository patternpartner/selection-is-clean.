#!/bin/bash
# B's creatures against A's at leg 6, in both engines: face.sh DIR
D=$1; export NP=4
INDEX=$PWD/lab/port/out-686/x-eq.html timeout ${T1:-1000} bash lab/port/out-681/earn.sh $D f687A-L6 f687B-L6 feq
timeout ${T2:-600} bash lab/port/out-681/earn.sh $D f687A-L6 f687B-L6 ftd
node lab/port/out-681/an-earn.js feq ftd | cut -c1-150
