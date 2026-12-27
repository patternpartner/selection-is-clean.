#!/bin/bash
# each arm's largest renderer (known by its cores), MB, every 2 seconds: a reload's peak falls between a minute's readings.  bash mem2.sh OUT SECONDS
E0=$((SECONDS+$2)); S0=$SECONDS; while [ $SECONDS -lt $E0 ]; do for p in $(pgrep -f -- '--type=renderer'); do echo "$((SECONDS-S0)) $(taskset -cp $p 2>/dev/null | sed 's/.*: //; s/-/,/') $(awk '/VmRSS/{r=$2}/VmHWM/{h=$2}END{print int(r/1024),int(h/1024)}' /proc/$p/status 2>/dev/null)"; done | sort -k2,2 -k3,3nr | awk 'NF>=4&&!s[$2]++' >> $1; sleep 2; done
