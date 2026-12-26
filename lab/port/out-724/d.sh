# long runs of the model with #722's rules.   bash d.sh OUT "ARM ARGS" ...
cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 INS=.4 DEL=.02 DUP=.2 R=4 TEN=8 RP=1 KNR=1 OVL=.1 GENS=4000 RG=4 CAPL=16000 TOUR=60 MU=.00002 NEAR=1 TAIL=20 NEART=1 PAIR=.5 NEARK=4 M=32768 OPENL=1024"; O=$1; shift
run(){ timeout 1690 ./bench-asks2-open $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
printf '%s\n' "$@" | xargs -P4 -I{} bash -c 'run "{}"' > ../out-724/$O; sort -s -t'|' -k1,1 ../out-724/$O | sed -E 's/away.*does ([0-9]+).*grade sum ([0-9]+) mean ([0-9.]+) \| mastered ever ([0-9]+).*length ([0-9]+) \| levels.*(BIRTHS up [0-9.]+ by [0-9.]+ down [0-9.]+).*STRUCT ([0-9]+) SPAN ([0-9 ]+) HEADS.*/things \1 grade \2 mean \3 ever \4 len \5 \6 STRUCT \7 SPAN \8/'
