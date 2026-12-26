# bash go.sh OUT "ARGS A" "ARGS B" ...   four at a time, the last word on a line is the arm
cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 INS=.4 DEL=.1 DUP=.2 R=4 TEN=${T:-6} RP=1 KNR=1 OVL=.1 GENS=${G:-2700} RG=4 CAPL=4000 TOUR=7 MU=.0002"; O=$1; shift
run(){ timeout 1650 ./bench-asks2-near $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
for x in "$@"; do echo "$x"; done | xargs -P4 -I{} bash -c 'run "{}"' > ../out-720/$O; python3 ../out-720/sum.py ../out-720/$O
