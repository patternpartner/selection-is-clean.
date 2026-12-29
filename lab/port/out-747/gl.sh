#!/bin/bash
# bash gl.sh OUT.wasm
clang --target=wasm32 -O3 -mbulk-memory -fno-builtin -nostdlib -fvisibility=hidden -Wl,--no-entry,--export-dynamic,--export-memory,--strip-all,-z,stack-size=16384 -o $1 "$(dirname $0)/gl.c" && ls -l $1
