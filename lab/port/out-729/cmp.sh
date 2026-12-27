# bash cmp.sh LEG prefix...   sums over the three universes
R=/home/user/selection-is-clean./lab/port; L=$1; shift; for p in "$@"; do K=0 REF=${REF:-/home/user/f727/B-L5-} node $R/ask-read.js $p$L-*.json | python3 -c "
import sys,json
T=[json.loads(l) for l in sys.stdin]
print('%-8s leg $L held %6.0f start %6.0f | common %6d core %7d coreN %5d own %6d wide %5d cut8 %8d | len %6.0f ni %s | core each %s'%(('$p',)+tuple(sum(t[k] for t in T)/3 for k in ('held','start'))+tuple(sum(t[k] for t in T) for k in ('common','core','coreN','own','ownWide','cut8'))+(sum(t['len'] for t in T)/3,[t['ni'] for t in T],[t['core'] for t in T])))"; done
