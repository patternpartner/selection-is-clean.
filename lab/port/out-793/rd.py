# python3 rd.py PREFIX "SEEDS" "arms": generations taken a law (geometric mean), and laws given up
import math,sys,os
D=os.path.dirname(os.path.abspath(__file__)); P,S,A=sys.argv[1],sys.argv[2].split(),sys.argv[3].split()
def g(s,a): return [int((w:=l.split())[w.index('gens')+1]) for l in open(f'{D}/{P}{s}-{a}.txt')]
gm=lambda v: math.exp(sum(map(math.log,v))/len(v))
for a in A:
    print(a.ljust(7),' | '.join('%s: laws 2-9 %4.0f 10-18 %4.0f up %d'%(s,gm(g(s,a)[1:9]),gm(g(s,a)[9:18]),sum(x>=600 for x in g(s,a)[1:])) for s in S if os.path.exists(f'{D}/{P}{s}-{a}.txt') and len(g(s,a))==18))
