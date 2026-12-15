#!/bin/bash
# #609 retest: one #long field alone per launch, ARM=A|B, RUN=name; engine copies frozen in the scratch dir
cd "$(dirname "$0")/../../.."; SP=$1; ARM=$2; RUN=$3
HASH='#long' SECS=1200 EVERY=60 ENGINE=$SP/rk-$ARM.html OUT=lab/port/out-609c/$RUN.jsonl node lab/port/field-rate.js > lab/port/out-609c/$RUN.log 2>&1
echo done > lab/port/out-609c/$RUN.done
