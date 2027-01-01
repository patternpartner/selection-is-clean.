#!/usr/bin/env python3
# #778: HOW MANY KINDS OF ORGANISM A SAVED UNIVERSE HOLDS.   python3 kindcount.py save.json ...      (a second a save; the kind of a creature is column 20 of its row)
# alive, names in use, kinds of a fortieth or more, exp(Shannon), 1/Simpson, share of the commonest, and how many of the kinds of a fortieth or more were already that in the save given before (names last through a reload since #755)
import json,sys,math
from collections import Counter
last=None
for f in sys.argv[1:]:
    c=Counter(w[20] for w in json.loads(json.load(open(f))['p'])['rows']); n=sum(c.values()); p=[v/n for v in c.values()]; big={k for k,v in c.items() if v>=.025*n}
    print(f.split('/')[-1][:-5].ljust(18),'alive',n,'names',len(c),'kinds',len(big),'shannon %.1f simpson %.1f commonest %.2f'%(math.exp(-sum(x*math.log(x) for x in p)),1/sum(x*x for x in p),max(p)),'' if last is None else 'also in the last %d'%len(big&last)); last=big
