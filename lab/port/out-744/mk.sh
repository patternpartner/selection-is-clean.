#!/bin/bash
# engine.html -> out-744/xD.html
cd "$(dirname $0)"; W=/tmp/claude-0/s/325846013040/scratchpad/dd.wasm; bash cc.sh $W && python3 dd.py ${1:-../../../engine.html} xD.html $W
