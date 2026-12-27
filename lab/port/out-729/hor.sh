# bash hor.sh NAME ENGINE.html "KNOBS" U LEGS START TICKS    one universe, many legs
R=/home/user/selection-is-clean./lab/port; cd /home/user/s729; env ${3//,/ } LEGS=$5 TICKS=${7:-2100} OUT=$1- node $R/ask-sim.js $R/$2 $6$4.json > /dev/null 2> $1-$4.log
