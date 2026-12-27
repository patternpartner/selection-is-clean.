#!/bin/bash
# the largest renderer of each arm (known by its cores) each minute, MB:  bash mem.sh OUT MINUTES
for ((m=1;m<=$2;m++)); do sleep 60; for p in $(pgrep -f -- '--type=renderer'); do echo "$((m*60)) $(taskset -cp $p 2>/dev/null | sed 's/.*: //; s/-/,/') $(( $(awk '/VmRSS/{print $2}' /proc/$p/status 2>/dev/null || echo 0) / 1024 ))"; done | sort -k2,2 -k3,3nr | awk '!s[$2]++' >> $1; done
