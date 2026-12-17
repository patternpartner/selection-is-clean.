#!/bin/bash
# #633: does the wall-clock save land in a mature field? One leg from a copy of #601's saved field (27 universes at 12 inputs).
# Reads slot column 16 (worker sv: q queued, l landed, lt last landed tick, ms to land, w wall saves, busy, tk ticks).
cd /home/user/selection-is-clean.; O=lab/port/out-633; R=${R:-m1}; P=/home/user/mr633-$R
rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
UNION=bits PORT=8962 PROFILE=$P/prof SECS=${SECS:-1200} EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
[ -n "$KEEP" ] || rm -rf $P; echo done > $O/$R.done
