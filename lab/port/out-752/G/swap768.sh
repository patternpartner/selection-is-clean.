#!/bin/bash
# At the leg 37/38 boundary: keep G's last save before #768 (L37, readable by older engines), then the field goes on with x768 from leg 38.
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n753
rm -rf $H/xprof; cp -a $H/prof $H/xprof; rm -f $H/xprof/Singleton*; PROFILE=$H/xprof PORT=8971 OUT=$H/saves/L37 unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $H/live/x37.log 2>&1; rm -rf $H/xprof; ls -la $H/saves | grep L37
