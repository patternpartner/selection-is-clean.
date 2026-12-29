#!/bin/bash
cd "$(dirname $0)" && clang --target=wasm32 -O3 -msimd128 -mbulk-memory -fno-builtin -nostdlib -fvisibility=hidden -Wl,--no-entry,--export-dynamic,--export-memory k.c -o k.wasm && ls -l k.wasm
