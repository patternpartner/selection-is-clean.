#!/bin/bash
# the engine's diagram module: C to WebAssembly to base64.  bash cc.sh OUT.wasm
clang --target=wasm32 -O3 -mbulk-memory -nostdlib -Wl,--no-entry -Wl,--import-memory -Wl,-z,stack-size=65536 -Wl,--export=__heap_base -Wl,--strip-all $(for f in setup room leaf mk and nand run regs state keyof oldkey count mark sweep sweepat shown stamp limit lost grade inputs seen full R I O KA KB K2 strip; do echo -Wl,--export=$f; done) -o $1 "$(dirname $0)/dd.c"
