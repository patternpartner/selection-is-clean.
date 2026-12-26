# today's world 500 steps from founders, then today's world on, or #721's change, 500 more. seeds 141-146
cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 INS=.4 DEL=.1 DUP=.2 R=4 TEN=2 RP=1 KNR=1 OVL=.1 GENS=1000 RG=4 CAPL=4000 TOUR=20 MU=.0002 NEAR=1 TAIL=60 M=8192"
run(){ timeout 1600 ./bench-asks2-tip $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
for s in 141 142 143 144 145 146; do echo "SEED=$s"; echo "SEED=$s SWAT=500 NEARL=1 TOURL=60 TAILL=20 TIP=1"; done | xargs -P4 -I{} bash -c 'run "{}"' > ../out-721/decision.txt; python3 ../out-721/sum.py ../out-721/decision.txt
