cd "$(dirname "$0")"; B="INS=.95 DUP=0 INSN=2"
G=3000 T=6 bash go.sh design6a.txt "SEED=2 $B TAIL=20 TOUR=60" &
G=1500 T=3 bash go.sh design6b.txt "SEED=2 $B TAIL=20 TOUR=200" "SEED=2 $B TAIL=40 TOUR=60" "SEED=2 $B TAIL=20 TOUR=60 DEL=.2" & wait
