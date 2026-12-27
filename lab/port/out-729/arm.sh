# bash arm.sh NAME ENGINE "KNOBS" UNIVERSES   from F18's A at leg 5
R=/home/user/selection-is-clean./lab/port; for u in $4; do env $3 LEGS=${LEGS:-3} OUT=$1- node $R/ask-sim.js $R/out-728/$2.html /home/user/f728/A-L5-$u.json 2>&1 | tail -1 | sed 's/^.* \([0-9]* s\)$/'$1' '$u' \1/'; done
