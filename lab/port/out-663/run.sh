#!/bin/bash
# #663 design (node): fresh 12-input-capable worlds (start at five, open to twelve), the paid grade's ceiling 255 (shipped) against 4095
# (above every refusal line: the refusal at half of noise is the only ceiling). 3 seeds x 2 arms, 6,000 ticks, EVERY=1000 rows on stderr.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-663
one(){ f=$O/$1-s$2; [ -s $f.json ] && return; env TASKS=1 SEED=$2 TICKS=6000 EVERY=1000 TASK_ZMAX=$3 timeout 1650 node lab/port/digest.js > $f.json 2> $f.rows; }
one base 11 255 & one z4k 11 4095 & one base 12 255 & wait
one z4k 12 4095 & one base 13 255 & one z4k 13 4095 & wait; echo done
