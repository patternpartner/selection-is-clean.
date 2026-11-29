#!/bin/bash
# #485 (PREREG-pays32.md): run the next unfinished pair of the registered set, one pair per launch.
cd "$(dirname "$0")/../.."; OUT=lab/port/out-pays32-set; mkdir -p $OUT /home/user/p32-edir
for k in 1 2 3 4 5 6 7 8; do [ -e $OUT/p$k.done ] && continue
  rm -f $OUT/p$k-*; EDIR=/home/user/p32-edir OUT=$OUT TAG=p$k NAME=pays32 FROM="__tk('__TASK_PAYS',8)" TO="__tk('__TASK_PAYS',32)" SECS=1200 lab/port/field-pair.sh
  echo "pair $k done"; exit 0; done; echo "all 8 done"
