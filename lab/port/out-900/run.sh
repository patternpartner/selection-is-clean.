cd "$(dirname "$0")/../bench"; export A="P=1700 EV=5 R=16 RP=1 KNR=1 OVL=.1 RG=4 CAPL=4000 NZL=4 TOUR=60 NEAR=1 TAIL=20 NEART=1 PAIR=.5 NEARK=8 M=32768 OPENL=256 NKC=64 OLDG=20 FORG=1 PAYG=1 INS=.8 DEL=.02 DUP=.2 MU=.000005 NI=8 SPIN=.1 GENS=${GENS:-6000} TEN=${TEN:-10}"; O=$1; shift
run(){ timeout 1700 ./bench-asks2-${B:-web6} $A $1 | stdbuf -oL paste - - | sed -uE "s/^REG +/$1 | /"; }; export -f run
printf '%s\n' "$@" | taskset -c ${CO:-2,3} xargs -P${PAR:-2} -I{} bash -c 'run "{}"' > ../out-900/$O; date -u
