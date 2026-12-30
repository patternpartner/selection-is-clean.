#!/bin/bash
# #752 G's leg-16 readings, spread over leg boundaries (each stage alone between two legs; finished parts kept).  bash read16.sh STAGE
#   g: G's L16 by prog.sh (x756)            f: F's L16 again with today's reader (x751), so line 7 compares one reader
#   l: line 6, lines.js L16 against L8      c: #764's check, L8 -> L16, three universes      gen: mean generations (per copy)
cd /home/user/selection-is-clean. || exit 1; S=$1; O=lab/port/out-752/G/r16; T=/tmp/claude-0/s/960616844022/scratchpad; mkdir -p $O /home/user/n753/keys /home/user/n752/keys2; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O T
rd(){ [ -s $O/$2-$1.json ] || { KEYS=$4/$2-$1.keys.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/k$2$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js $3 $5/$1.json 2>/dev/null | grep '^{' > $O/$2-$1.tmp && [ -s $O/$2-$1.tmp ] && mv $O/$2-$1.tmp $O/$2-$1.json; rm -f $T/k$2$1-*; }; }; export -f rd
li(){ [ -s $O/lines-$1.json ] || { EARLY=/home/user/n753/saves/L8-$1.json LEGS=1 TICKS=0 RELOAD=0 OUT=$T/l$1- PATCH=lab/port/out-752/lines.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-752/x756.html /home/user/n753/saves/L16-$1.json 2>$O/lines-$1.err | grep '^{' > $O/lines-$1.tmp; [ -s $O/lines-$1.tmp ] && mv $O/lines-$1.tmp $O/lines-$1.json; rm -f $T/l$1-*; }; }; export -f li
t0=$(date +%s)
case $S in
 g) echo "L16-collective L16-u0 L16-u1" | tr ' ' '\n' | xargs -P3 -I{} bash -c 'rd {} G lab/port/out-752/x756.html /home/user/n753/keys /home/user/n753/saves';;
 f) echo "L16-collective L16-u0 L16-u1" | tr ' ' '\n' | xargs -P3 -I{} bash -c 'rd {} F lab/port/out-752/x751.html /home/user/n752/keys2 /home/user/n752/saves';;
 l) echo "collective u0 u1" | tr ' ' '\n' | xargs -P3 -I{} bash -c 'li {}';;
 c) for u in collective u0 u1; do bash lab/port/out-752/c764/run.sh /home/user/n753/saves/L8-$u.json /home/user/n753/saves/L16-$u.json; done > $O/c764.txt;;
 gen) node --max-old-space-size=3000 lab/port/out-752/gen.js /home/user/n753/saves/L16-*.json > $O/gen16.txt;;
esac
echo "stage $S $(( $(date +%s)-t0 )) s" >> $O/timing.txt; ls $O
