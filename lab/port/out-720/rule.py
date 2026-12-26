import re,math
D={}
for l in open('decision.txt'):
    if l.split('|')[1].split()[0]!='1000': continue
    g=lambda p:float(re.search(p,l)[1]); D[int(l[5:8]),'n' if 'SWAT' in l else 'o']=(g(r'home ([\d.]+)'),g(r'home [\d.]+ away ([\d.]+)'),g(r'by 43: (\d+)'),g(r'above2 (\d+)'),g(r'above2 \d+ grade (\d+)'))
S=range(131,137); G=lambda v:math.exp(sum(map(math.log,v))/len(v))
for n,k,x in(('a held',0,1.5),('b things',2,1.5),('c free number',3,1.5),('c free grade',4,1.5)): v=[D[s,'n'][k]/D[s,'o'][k] for s in S]; print('HOLDS' if G(v)>=x and (k or min(v)>1) else 'FAILS',n,'%.2f'%G(v),'least %.2f'%min(v))
h=sum(D[s,'n'][0]/D[s,'n'][1] for s in S)/6; print('HOLDS' if h>=1.8 else 'FAILS','d home over away %.2f'%h)
