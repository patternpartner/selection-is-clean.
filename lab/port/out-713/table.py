# python3 table.py [DIR]: held, grade sum and generation, B over A, leg by leg
import re,sys,glob,os
O=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__)); D={}; U=('collective','u0','u1')
for f in glob.glob(O+'/asks-leg*.txt'):
    for l in open(f):
        m=re.match(r'([ABO])-L(\d+)-(\S+)\s+creatures \d+ generation (\d+) \| held ([\d.]+) grade sum ([\d.]+)',l); D[m[1],int(m[2]),m[3]]=[float(x) for x in m.groups()[3:]]
b=sorted({k[0] for k in D}); M=lambda a,L,k:sum(D[a,L,u][k] for u in U)/3
x,y=(b[0],b[1]) if b!=['B','O'] else ('O','B')
for L in sorted({k[1] for k in D}): print('leg %2d gen %3.0f %3.0f | held %5.1f %5.1f = %.2f (%s) | grade %5.1f %5.1f = %.2f'%(L,M(x,L,0),M(y,L,0),M(x,L,1),M(y,L,1),M(y,L,1)/M(x,L,1),' '.join('%.2f'%(D[y,L,u][1]/D[x,L,u][1]) for u in U),M(x,L,2),M(y,L,2),M(y,L,2)/M(x,L,2)))
