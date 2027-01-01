# #784: has a universe's world of circuits gone round (ask.st: the words a circuit starts from once old pieces are dropped), and how wide is it.  python3 -I cuts.py L4 L8 ...
import json,sys,hashlib
for L in sys.argv[1:]:
    for u in('u0','collective','u1'):
        a=json.loads(json.load(open(f'/home/user/h784/saves/{L}-{u}.json'))['p'])['world']['ask']; s=a.get('st')
        print(L,u,'inputs',a.get('ni'),'start',hashlib.sha1(json.dumps(s,sort_keys=True).encode()).hexdigest()[:8] if s else 'none','asks n',a.get('n'),'looks',a.get('lk'),{k:v for k,v in a.items() if isinstance(v,(int,float)) and k not in('v','rg','ni','rn','s','n','lk')})
