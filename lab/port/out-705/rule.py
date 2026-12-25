# #806 (#705 model) decision, as amended 25 Dec 00:06: per seed 51-56, arms pick (REUSE=1), today (REUSE=0), unpaid (MODE=1 REUSE=1).
import re,os,sys
D='lab/port/out-705/runs'; S=range(51,57); m=lambda x:sum(x)/len(x)
def rd(t):
    f=f'{D}/{t}.txt'
    if not os.path.exists(f'{D}/{t}.ok'): return None
    rows=[l for l in open(f) if 'tallest' in l]
    g=lambda p,c=int:[c(re.search(p,l).group(1)) for l in rows]
    return dict(T=g(r'tallest (\d+)'),G=g(r'hardest done by a tenth (\d+)'),C=g(r'creature does ([\d.]+)',float),top=g(r'top level +(\d+)'))
ok={k:0 for k in ('Tgo','Tx','Ggo','Gx','ten')}; n=0
for s in S:
    p,t,u=rd(f'x-pick-s{s}'),rd(f'x-today-s{s}'),rd(f'x-unpaid-s{s}')
    if not (p and t): print('seed',s,'missing'); continue
    n+=1; r=dict(Tgo=m(p['T'][7:10])/max(1e-9,m(p['T'][2:5])), Tx=m(p['T'][7:10])/max(1e-9,m(t['T'][7:10])), Ggo=m(p['G'][7:10])/max(1e-9,m(p['G'][2:5])), Gx=m(p['G'][7:10])/max(1e-9,m(t['G'][7:10])))
    ten=p['C'][-1]>=10
    for k,th in (('Tgo',1.2),('Tx',1.5),('Ggo',1.2),('Gx',1.5)): ok[k]+=r[k]>=th
    ok['ten']+=ten
    print(f"seed {s}: TALLEST pick {' '.join(map(str,p['T']))} | today {' '.join(map(str,t['T']))}"+(f" | unpaid {' '.join(map(str,u['T']))}" if u else ''))
    print(f"         GRADE(tenth) pick {' '.join(map(str,p['G']))} | today {' '.join(map(str,t['G']))}"+(f" | unpaid {' '.join(map(str,u['G']))}" if u else ''))
    print(f"         does pick {p['C'][-1]:.0f} today {t['C'][-1]:.0f}"+(f" unpaid {u['C'][-1]:.0f}" if u else '')+f" | tallest 8-10/3-5 {r['Tgo']:.2f}, /today {r['Tx']:.2f} | grade 8-10/3-5 {r['Ggo']:.2f}, /today {r['Gx']:.2f}")
print(f"seeds {n}: tallest going on {ok['Tgo']}/6, tallest 1.5x today {ok['Tx']}/6, grade going on {ok['Ggo']}/6, grade 1.5x today {ok['Gx']}/6, does >=10 {ok['ten']}/6  (each needs 5 of 6)")
