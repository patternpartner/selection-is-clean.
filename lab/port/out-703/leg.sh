#!/bin/bash
# bash lab/port/out-703/leg.sh LEG   (F5; the measuring session sets O=lab/port/out-703/N and its own F)
cd /home/user/selection-is-clean. || exit 1; export O=${O:-lab/port/out-703} F=${F:-/home/user/f703-}
bash lab/port/out-702/legs.sh $1
