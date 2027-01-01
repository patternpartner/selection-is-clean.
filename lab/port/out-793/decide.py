import math,os
D=os.path.dirname(os.path.abspath(__file__)); S=range(21,29)
def g(s,a):
    L=[l.split() for l in open(f'{D}/u{s}-{a}.txt')]; assert len(L)==18,(s,a,len(L)); return [int(w[w.index('gens')+1]) for w in L]
gm=lambda v: math.exp(sum(map(math.log,v))/len(v)); a=b=c=0
for s in S:
    k,f,h=g(s,'0:300'),g(s,'1:0'),g(s,'2:300'); r=lambda x,i,j: gm([x[q]/k[q] for q in range(i,j)])
    A,B,C=r(f,1,18),r(f,9,18),r(h,1,18); a+=A>=1.3; b+=B>=1.3; c+=C>=1.3
    print('seed',s,'fresh/cut laws 2-18 %.2f, 10-18 %.2f | shuffled/cut %.2f | given up cut %d fresh %d shuffled %d'%(A,B,C,*[sum(x>=600 for x in z[1:]) for z in (k,f,h)]))
print('TRANSFER' if a>=6 and b>=5 and c>=6 else 'closed',a,b,c)
