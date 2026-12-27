# #728: today's circuits (#726's rules from step 1000), then a change at step 1500.  GENS, TEN.  bash sw.sh OUT "ARM" ...
cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 INS=.4 DEL=.02 DUP=.2 R=4 TEN=${TEN:-5} RP=1 KNR=1 OVL=.1 GENS=${GENS:-2500} RG=4 CAPL=16000 TOUR=60 MU=.00002 NEAR=1 TAIL=20 NEART=1 PAIR=.5 NEARK=4 M=32768 OPENL=1024 NEARL=1 NEARTL=1 PAIRL=.5 SWAT=1000 OLDGL=20 FORG=1 OPENLL=256 NKCL=64 NEARKL=8 PAYGL=1 INSL=.8 NI=16"; O=$1; shift
run(){ timeout 1690 ./bench-asks2-w10c $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
printf '%s\n' "$@" | xargs -P4 -I{} bash -c 'run "{}"' > ../out-728/$O; date -u
