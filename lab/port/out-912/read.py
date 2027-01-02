# the rule of PREREG.md: share of LATE (side 2)
import json
O='lab/port/out-912/r/'; U=('u0','u1','collective'); O2={'u0':('u1','collective'),'u1':('collective','u0'),'collective':('u0','u1')}
def R(n):
    L=[json.loads(l[8:]) for l in open(O+n+'.txt') if l.startswith('CONTEST')]; s=[x['2']['n']/(x['1']['n']+x['2']['n']) for x in L]; q=[s[round((len(s)-1)*k/4)] for k in range(5)]
    f=L[1]; print('%-16s end %.3f  quarters %s  pay a head at the first look %.0f / %.0f  held %.0f / %.0f  length %d / %d'%(n,s[-1],' '.join('%.2f'%v for v in q),f['1']['pay'],f['2']['pay'],f['1']['held'],f['2']['held'],f['1']['len'],f['2']['len'])); return s[-1]
C=[R('C-'+u) for u in U]; S=[R(f'S-{u}-{x}') for u in U for x in O2[u]]; E=[R('E-'+u) for u in U]; L=[R('L-'+u) for u in U]; m=lambda a:sum(a)/len(a)
print('control %.3f..%.3f'%(min(C),max(C)),'OK' if all(.3<=c<=.7 for c in C) else 'TOO NOISY: no ruling'); print('strangers %.3f, above half %d of 6'%(m(S),sum(s>.5 for s in S))); print("EARLY's world %.3f, LATE's world %.3f, difference %.3f, each %s"%(m(E),m(L),m(L)-m(E),[round(b-a,3) for a,b in zip(E,L)]))
print('LATER ARE BETTER' if m(S)>=.6 and sum(s>.5 for s in S)>=5 else 'EARLIER WERE BETTER' if m(S)<=.4 and sum(s<.5 for s in S)>=5 else 'EACH FITS ITS OWN TIME' if m(L)-m(E)>=.2 and all(b-a>=.2 for a,b in zip(E,L)) else 'ONLY DIFFERENT')
