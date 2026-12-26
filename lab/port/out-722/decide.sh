# today's world to step 500, then today's world on, or #722.  bash decide.sh OUT SEED...   both arms of a seed; read at 500, 1000, 1500
cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 INS=.4 DEL=.1 DUP=.2 R=4 TEN=3 RP=1 KNR=1 OVL=.1 GENS=1500 RG=4 CAPL=8000 TOUR=20 MU=.0002 NEAR=1 TAIL=60 M=8192"; O=$1; shift
run(){ timeout 1690 ./bench-asks2-dd $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
for s in "$@"; do echo "SEED=$s"; echo "SEED=$s SWAT=500 NEARL=1 NEARTL=1 PAIRL=.5 NEARKL=4 TAILL=20 TOURL=60 LOWL=1"; done | xargs -P4 -I{} bash -c 'run "{}"' > ../out-722/$O; python3 ../out-722/sum.py ../out-722/$O
