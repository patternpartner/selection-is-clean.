# #847b line 1's kinds half (u0): cumulative distinct kinds not splices (union of kindsNew over readings), gained per 10,000 field ticks, late (L48->56) over early (L8->24). python3 union.py
import json,re
T={}
for l in open('lab/port/out-847/legs.txt'):
    m=re.match(r'leg (\d+) ticks (\d+)',l)
    if m: T[int(m[1])]=int(m[2])
tk=lambda a,b: sum(T[i] for i in range(a+1,b+1))
U=set(); C={}; N={}
for L in (8,24,48,56):
    j=json.load(open('/home/user/n847/keys/L%d-u0.keys.json'%L)); k=set(j['kindsNew']); N[L]=len(k); U|=k; C[L]=len(U)
    print('L%d census kindsNew %d, union so far %d'%(L,N[L],C[L]))
e=(C[24]-C[8])/tk(8,24)*1e4; l=(C[56]-C[48])/tk(48,56)*1e4; m=(C[48]-C[24])/tk(24,48)*1e4
print('union gained per 10k field ticks: L8-24 %.0f, L24-48 %.0f, L48-56 %.0f; late/early %.3f'%(e,m,l,l/e))
