import re,math
D={}
for l in open('/home/user/selection-is-clean./lab/port/out-713/decision.txt'):
    s=int(re.search(r'SEED=(\d+)',l)[1]); a='GROWN' if 'CHRAT' in l else 'TWO' if 'SEX=1' in l else 'ONE' if 'SEX=0' in l else 'TODAY'
    g=lambda k:[float(x) for x in re.search(k+r' ([\d. ]+)',l)[1].split()]; D[s,a]=(g('does'),g('mean'),g('grade tenth'),g('len'))
c=[0]*3; G=[]
for s in range(91,97):
    T,W,O,R=(D[s,a] for a in('TODAY','TWO','ONE','GROWN')); a=W[0][4]/T[0][4]; b=W[0][9]/T[0][9]; o=W[0][9]/O[0][9]; r=R[0][9]/T[0][9]; f=lambda X:sum(x*y for x,y in zip(X[0][7:],X[1][7:])); G.append(f(W)/f(T)); L=[a>=1.3 and b>=1.3,o>=1.3,r>=1.05]; c=[x+y for x,y in zip(c,L)]
    print(s,'today %d %d two %d %d one %d grown %d'%(T[0][4],T[0][9],W[0][4],W[0][9],O[0][9],R[0][9]),'| gen300 %.2f gen600 %.2f | over one parent %.2f | grown %.2f | held x grade %.2f'%(a,b,o,r,G[-1]),'len',T[3][9],W[3][9],L)
print('pass on',c,'held x grade geo %.2f'%math.exp(sum(map(math.log,G))/6))
