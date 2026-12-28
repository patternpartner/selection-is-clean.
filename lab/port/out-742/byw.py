# mean grade of what is made in common, by the inputs needed (5..16), as a percentage of a coin flip's grade.  python3 byw.py REF:path...
import json,subprocess,sys
for p in sys.argv[1:]:
    t=subprocess.run(['git','show',p],capture_output=True,text=True).stdout if ':' in p else open(p).read(); d=json.loads(t[t.index('{'):t.rindex('}')+1])
    print(p.split('/')[-1],'held',round(d['held']/d['alive']) if d['held']>1e6 else d['held'],'kindsNew',d['kindsNew'],'| % of noise',' '.join('%.1f'%(float(x)/2.34) if x not in('-','') else '-' for x in str(d['meanBy']).replace(',',' ').split()),'| needs',d['needs'])
