# arm.sh NAME SAVE LEGS TICKS "KNOBS": simulate then read each leg
cd /home/user/selection-is-clean.; S=/tmp/claude-0/s/325846013040/scratchpad; export TMPDIR=$S TASKS=1 TASK_N0=8 TASK_NMAX=8; u=$(basename $2 .json); u=${u##*-}
env $5 PATCH=$PT LEGS=$3 TICKS=$4 BURST=45 OUT=$S/g/$1- timeout 1500 node lab/port/ask-sim.js ${ENGX:-lab/port/out-744/xD.html} $2 2>&1 | grep -o '.*rror.*\|{.*\|^gc.*' | sed "s/^/$1 /"
