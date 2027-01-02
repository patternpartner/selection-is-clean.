# the largest kind's share through a universe's whole recorded life (the river, kh.s).   python3 share.py SAVE...
import json,sys
for f in sys.argv[1:]:
    w=json.loads(json.loads(open(f).read())['p'])['world']; w=json.loads(w) if isinstance(w,str) else w; k=w['ask']['kh']; s=k['s']
    m=[max(x[1::2])/max(1,sum(x[1::2])) for x in s]; n=[sum(c>=.025*sum(x[1::2]) for c in x[1::2]) for x in s]
    print(f.split('/')[3],f.split('/')[-1][:-5],'rows',len(s),'x',k.get('x'),'largest:',' '.join('%d'%(100*v) for v in m[::max(1,len(m)//40)]),'| over half in %.2f of rows after the first tenth, longest run'%(sum(v>.5 for v in m[len(m)//10:])/max(1,len(m)-len(m)//10)),max((len(r) for r in ''.join('1' if v>.5 else '0' for v in m[len(m)//10:]).split('0')),default=0),'| kinds',' '.join(map(str,n[::max(1,len(n)//20)])))
