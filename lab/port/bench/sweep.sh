#!/bin/bash
# one argument line per stdin line, four at a time: lines 2, 5 and 10 of each run.  LINES_SHOWN, PROG
export PROG=${PROG:-./bench-asks} SHOW=${SHOW:-2p;5p;10p}
one(){ timeout ${LIM:-280} $PROG "$@" | sed -n "$SHOW" | sed "s/^/[$*] /" | cut -c1-240; }; export -f one; export LIM
xargs -P 4 -I{} bash -c 'one {}'
