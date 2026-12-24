#!/bin/bash
# each arm's leg-6 creatures against their COMMON ANCESTORS (378 minutes) at equal steps; then #686's 252>378 at 264 steps. own.sh DIR
D=$1; export NP=4; while pgrep -f "out-687/face.sh" >/dev/null; do sleep 3; done
INDEX=$PWD/lab/port/out-686/x-eq.html bash lab/port/out-681/earn.sh $D f683A-L6 f687B-L6 ancB
INDEX=$PWD/lab/port/out-686/x-eq.html bash lab/port/out-681/earn.sh $D f683A-L6 f687A-L6 ancA
INDEX=$PWD/lab/port/out-686/x-264.html bash lab/port/out-681/earn.sh $D f681-L9 f683A-L6 e264
node lab/port/out-681/an-earn.js feq ftd ancB ancA e264 | cut -c1-150
