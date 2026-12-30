#!/bin/bash
# #752 line 6: the largest kind cut to 3% of the living; how many it holds after each of three legs.  bash inv.sh CORE WORLD(save) SEED share|random|unshared
cd /home/user/selection-is-clean.; C=$1 W=$2 S=$3 M=$4; N=inv-$W-$S-$M; O=/home/user/evo/$N.txt; grep -q -- "-3-u" $O 2>/dev/null && exit 0; X=(TASK_ASKKG=2 CUT=.03); [ $M = random ] && X+=(TASK_ASKKT=1); [ $M = unshared ] && X=(TASK_ASKKG=2 TASK_ASKKSH=0 CUT=.03)
SEED=$S RELOAD=0 LEGS=3 ENG=lab/port/out-752/xK3.html bash lab/port/out-752/sim.sh $N $C /home/user/evo/$W.json kin "${X[@]}"; rm -f /home/user/evo/$N-*.json
