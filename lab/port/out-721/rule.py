import re,math
D={}
for l in open('decision.txt'):
    if l.split('|')[1].split()[0]!='1000': continue
    g=lambda p:float(re.search(p,l)[1]); D[int(l[5:8]),'n' if 'SWAT' in l else 'o']=(g(r'home ([\d.]+)'),g(r'home [\d.]+ away ([\d.]+)'),g(r'by 43: \d+ \((\d+)\)'),g(r'above2 (\d+)'),g(r'above2 \d+ grade (\d+)'),g(r'length (\d+)'))
S=range(141,147); G=lambda v:math.exp(sum(map(math.log,v))/len(v))
R=lambda k:[D[s,'n'][k]/D[s,'o'][k] for s in S]
def say(ok,n,v): print('HOLDS' if ok else 'FAILS',n,'%.2f'%G(v),' '.join('%.2f'%x for x in v))
v=R(2); say(G(v)>=1.4 and sum(x>1 for x in v)>=5,'a grade of common things',v)
v=R(4); say(G(v)>=1.4,'b FREE grade',v); v=R(3); say(G(v)>=1,'b FREE number',v); v=R(0); say(G(v)>=.95,'c held',v)
v=[D[s,'n'][0]/D[s,'n'][1] for s in S]; say(G(v)>=1.8,'d home over away',v); v=R(5); say(G(v)<=1.1,'e length',v)
