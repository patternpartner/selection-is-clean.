# #910 design read: per leg skills at one time, held, grade, never-seen kinds (not at the start nor at any earlier reading), largest kind.   python3 read.py
import json,glob,os,re
D='/home/user/s910/'; O=os.path.dirname(os.path.abspath(__file__))+'/r/'
for f in sorted(glob.glob(O+'*.log'),key=lambda x:(x.split('-')[2],x.split('-s')[1],x)):
    T=os.path.basename(f)[:-4]; u=T.split('-')[2]; L=[json.loads(x) for x in open(f) if x.startswith('{')]; seen=set(json.load(open(f'/home/user/h907/read/keys-10-{u}.json'))['kindsNew']); nw=[]; gr=[]
    for l in range(1,len(L)+1):
        d=json.load(open(f'{D}{T}/keys-{l}.json')); V=dict(zip(d['kindsNew'],d['newV'])); w=set(V)-seen; nw.append(len(w)); gr+=[V[k] for k in w]; seen|=w
    e=open(f[:-4]+'.err').read(); big=[x.split(',')[0] for x in re.findall(r'"kSizes":"([^"]*)"',e)]
    print(T,'never seen',nw,sum(nw),'grade %.1f'%(sum(gr)/max(1,len(gr))),'| at once',[x['kinds'] for x in L],'| held',[round(x['held']) for x in L],'| largest',big)
