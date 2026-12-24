# #806 (#705 model): TALLEST per tenth, "a creature does", per run; design pick = largest mean TALLEST over tenths 6-10 (seeds pooled).
import re,glob,sys,os,collections
D='lab/port/out-705/runs'; pre=sys.argv[1] if len(sys.argv)>1 else 'd-'
R={}
for f in sorted(glob.glob(f'{D}/{pre}*.txt')):
    t=os.path.basename(f)[:-4]; rows=[l for l in open(f) if 'tallest' in l]
    R[t]=([int(re.search(r'tallest (\d+)',l).group(1)) for l in rows],[float(re.search(r'creature does ([\d.]+)',l).group(1)) for l in rows],[int(re.search(r'top level +(\d+)',l).group(1)) for l in rows], os.path.exists(f'{D}/{t}.ok'))
m=lambda x:sum(x)/len(x) if x else float('nan')
for t,(T,C,L,ok) in R.items(): print(f'{t:24s} ok={int(ok)} tallest {" ".join(map(str,T))} | does {" ".join("%.0f"%c for c in C)} | top {" ".join(map(str,L))}')
if pre=='d-':
    A=collections.defaultdict(list)
    for t,(T,C,L,ok) in R.items(): A[t.rsplit('-s',1)[0]].append(m(T[5:10]))
    for a,v in sorted(A.items(),key=lambda x:-m(x[1])): print(f'{a:20s} mean tallest tenths 6-10: {m(v):.2f}  per seed {" ".join("%.1f"%x for x in v)}')
