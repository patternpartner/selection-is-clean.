cd "$(dirname "$0")"; A=(); for s in "$@"; do A+=("SEED=$s M=8192" "SEED=$s"); done; bash d.sh decision.txt "${A[@]}" > decision-sum.txt
