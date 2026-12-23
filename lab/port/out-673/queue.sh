#!/bin/bash
cd /home/user/selection-is-clean./lab/port/out-673 || exit 1
while pgrep -f "out-673/run.sh phone" >/dev/null; do sleep 3; done
{ for a in echo far; do for s in 11 12 13; do echo phone-$a-$s; done; done; for s in 11 12 13; do for a in deaf echo ground intact far; do echo desk-$a-$s; done; done; } | timeout 1700 xargs -P 4 -n 1 bash ./one.sh; echo done
