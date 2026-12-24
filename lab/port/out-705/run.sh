#!/bin/bash
# #705 model (#806, measuring session): one run per line of a list (TAG PROG ARGS...), four at a time, skips finished runs (.ok marker).
#   bash lab/port/out-705/run.sh lab/port/out-705/design.list     (from the repo root; binaries built in lab/port/bench)
cd /home/user/selection-is-clean./lab/port/bench || exit 1; O=../out-705/runs; mkdir -p $O
BASE="P=1700 TRUNC=.1 EV=1 COST=0 TH=10 B=.03 SDN=.15 M=512 CAPL=1000 MU=.002 INS=.2 DEL=.1 DUP=.05 R=4"
one(){ set -- $1; t=$1; p=$2; shift 2; [ -e $O/$t.ok ] && exit 0; echo "$p $BASE $*" > $O/$t.args; timeout ${LIM:-1700} ./$p $BASE "$@" > $O/$t.txt 2> $O/$t.err && touch $O/$t.ok; }
export -f one; export O BASE LIM
grep -v '^#' "$OLDPWD/$1" | grep . | xargs -P ${J:-4} -I{} bash -c 'one "{}"'
