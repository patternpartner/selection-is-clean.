#!/bin/bash
# two seeds at a time on cores 2,3; resumable by seed:  run.sh SEED SEED
cd "$(dirname "$0")"; c=2; for s in "$@"; do (timeout 1750 taskset -c $c ../bench/bench-foresee SEED=$s R=64 HS=1 WD=31 STR=1 FLIP=0 LAD=.9 AHEAD=1 GENS=10000 CAP=12000 > s$s.txt; echo $? >> s$s.txt) & c=$((c+1)); done; wait
