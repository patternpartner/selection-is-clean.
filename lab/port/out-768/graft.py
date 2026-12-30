#!/usr/bin/env python3
# python3 graft.py WHOLE.json CIRCUITS.json OUT.json   a universe's save with the circuits ask-sim.js grew from it: a long life's memory without living it
import json,sys
w=json.load(open(sys.argv[1])); P=json.loads(w['p']); C=json.loads(json.load(open(sys.argv[2]))['p'])
assert len(P['rows'])==len(C['rows'])
for r,c in zip(P['rows'],C['rows']): r[18:21]=c[18:21]
P['world']['ask']=C['world']['ask']; w['p']=json.dumps(P,separators=(',',':')); json.dump(w,open(sys.argv[3],'w')); print('ok')
