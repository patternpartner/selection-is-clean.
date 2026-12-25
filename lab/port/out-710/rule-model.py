import re
D={}
for l in open('lab/port/out-710/decision.txt'):
    s=int(re.search(r'SEED=(\d+)',l)[1]); a='UNPAID' if 'MODE=1' in l else 'HARD' if 'UP=1' in l else 'TODAY'
    g=lambda k:[float(x) for x in re.search(k+r' ([\d. ]+)',l)[1].split()]
    D[s,a]=(g('does'),g('grade tenth'),g('mean'))
m=lambda v,i,j:sum(v[i:j])/(j-i); c=[0]*5
for s in range(81,87):
    H,T,U=(D[s,a] for a in('HARD','TODAY','UNPAID')); a=m(H[2],7,10)/m(T[2],7,10); b=m(H[1],7,10)/m(T[1],7,10); g=m(H[2],7,10)/m(H[2],2,5); d=H[0][-1]; u=U[0][-1]/d
    L=[a>=1.5,b>=2,g>=1.2,d>=40,u<.1]; c=[x+y for x,y in zip(c,L)]; print(s,'mean grade %.1fx  hardest %.1fx  going on %.2f  does %.0f  unpaid %.2f'%(a,b,g,d,u),L)
print('pass on',c)
