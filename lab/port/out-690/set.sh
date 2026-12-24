#!/bin/bash
S=$1; O=lab/port/out-690; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
{ for s in ${SEEDS:-2 3}; do for f in f679-B f687A-L6 f680-A f683A-L6; do for u in u0 u1 collective; do echo "$f-$u-$s X=$S/$f-$u.json SEED=$s FROM=lab/port/out-689/$f-$u-$s.json OUT=$O/$f-$u-$s.json"; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; grep -q "\"min\"" '$O'/$n.json 2>/dev/null || env "$@" node '$O'/pare-run.js 2> '$O'/$n.err; [ -s '$O'/$n.err ] || rm -f '$O'/$n.err'
