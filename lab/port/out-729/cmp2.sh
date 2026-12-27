R=/home/user/selection-is-clean./lab/port; cd /home/user/s729; L=$1; shift; for p in "$@"; do K=0 REF=/home/user/f728/A-L5- node $R/ask-read.js $p-$L-u0.json $p-$L-collective.json | python3 -c "
import sys,json
T=[json.loads(l) for l in sys.stdin]; S=lambda k:sum(t[k] for t in T)
B=[sum(int(t['bandsN'].split()[b]) for t in T) for b in range(6)]; print('%-8s L$L held %6.0f start %6.0f | things %6d mean %5.1f struct %7d near %4d | core %7d /%5d own %6d | UNDER 1/4: things %6d core %7d /%5d own %6d | len %6.0f var %4d'%('$p',S('held')/2,S('start')/2,S('common'),S('grade')/S('common'),S('struct'),S('near'),S('core'),S('coreN'),S('own'),sum(B[:4]),S('coreQ'),S('coreQN'),S('ownQ'),S('len')/2,S('variety')/2))"; done
