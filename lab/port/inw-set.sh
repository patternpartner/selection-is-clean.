#!/bin/bash
# #489 (PREREG-inw.md): run the next unfinished pair of the registered set, one pair per launch.
cd "$(dirname "$0")/../.."; OUT=lab/port/out-inw-set; mkdir -p $OUT /home/user/inw-edir
for k in 1 2 3 4 5 6 7 8; do [ -e $OUT/p$k.done ] && continue
  rm -f $OUT/p$k-*; EDIR=/home/user/inw-edir OUT=$OUT TAG=p$k NAME=inw10 FROM="__tk('__TASK_INW',20)" TO="__tk('__TASK_INW',10)" SECS=1200 lab/port/field-pair.sh
  echo "pair $k done"; exit 0; done; echo "all 8 done"
