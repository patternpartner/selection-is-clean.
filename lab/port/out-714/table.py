# python3 table.py [DIR]: B over A leg by leg, and home over away in B
import re,sys,glob,os,math
O=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__)); D={}; U=('collective','u0','u1')
for f in glob.glob(O+'/asks-leg*.txt'):
    for l in open(f):
        m=re.match(r'([AB])-L(\d+)-(\S+)\s+creatures \d+ generation (\d+) \| held ([\d.]+) grade sum ([\d.]+) .*HEADS (\d+) grade (\d+) \| home ([\d.]+) away (\S+) \| regions (\S+)',l); D[m[1],int(m[2]),m[3]]=[float(m[i]) for i in(4,5,6,7,8)]+[m[10],m[11]]
M=lambda a,L,k:sum(D[a,L,u][k] for u in U)/3
for L in sorted({k[1] for k in D}):
    r=lambda k:M('B',L,k)/M('A',L,k); print('leg %2d gen %3.0f %3.0f | different things, same heads %3.0f %3.0f = %.2f (%s) | their grade %.2f | a creature holds %.1f %.1f = %.2f | home/away %s | regions %s'%(L,M('A',L,0),M('B',L,0),M('A',L,3),M('B',L,3),r(3),' '.join('%.2f'%(D['B',L,u][3]/D['A',L,u][3]) for u in U),r(4),M('A',L,1),M('B',L,1),r(1),' '.join('%.2f'%(D['B',L,u][1]/max(.01,float(D['B',L,u][5]))) for u in U),' '.join(D['B',L,u][6] for u in U)))
