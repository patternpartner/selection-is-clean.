#!/usr/bin/env python3
# python3 tab.py START NAMES...   gained since START
import json,sys,re
H='/home/user/evo768/'; g=lambda n:json.load(open(H+f'r/{n}.json')); s=g(sys.argv[1])
for n in sys.argv[2:]:
    try: x=g(n)
    except Exception as e: print(n,'-'); continue
    ms=re.findall(r'([\d.]+) ms a tick',open(H+n+'.txt').read()); d=lambda k:x.get(k,0)-s.get(k,0)
    print(f"{n:10} new kinds +{d('kindsNew'):8} strict +{d('strict'):8} hardness {d('sum')/max(1,d('kindsNew')):6.1f} common +{d('common'):8} kinds {x.get('kindsN','')} | {' '.join(ms)} ms a tick")
