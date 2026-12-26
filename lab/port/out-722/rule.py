import re,math,glob
D={}
for f in sorted(glob.glob('decision-*.txt')):
  for l in open(f):
    t=int(l.split('|')[1].split()[0]); g=lambda p:float(re.search(p,l)[1]); D[int(l[5:8]),'n' if 'SWAT' in l else 'o',t]=(g(r'home ([\d.]+)'),g(r'home [\d.]+ away ([\d.]+)'),g(r'by 43: (\d+)'),g(r'STRUCT (\d+)'),g(r'length (\d+)'),g(r'by 43: \d+ \((\d+)'))
S=range(151,157); G=lambda v:math.exp(sum(map(math.log,v))/len(v)); R=lambda k,t:[D[s,'n',t][k]/D[s,'o',t][k] for s in S]
def say(ok,n,v): print('HOLDS' if ok else 'FAILS',n,'%.2f'%G(v),' '.join('%.2f'%x for x in v)); return ok
v=R(0,1000); ok=[say(G(v)>=1.4 and min(v)>1,'a held',v)]; b=R(2,1000); ok.append(say(G(b)>=1.35,'b things',b)); c=R(3,1000); ok.append(say(G(c)>=1.5,'c STRUCT',c)); v=[D[s,'n',1000][0]/D[s,'n',1000][1] for s in S]; ok.append(say(G(v)>=1.8,'d home over away',v))
v=R(3,1500); ok.append(say(G(v)>=.9*G(c),'e STRUCT at 1,500',v)); v=R(2,1500); ok.append(say(G(v)>=.9*G(b),'e things at 1,500',v)); print('ALL' if all(ok) else 'NOT ALL'); say(1,'(reported) held at 1,500',R(0,1500)); say(1,'(reported) length at 1,500',R(4,1500)); say(1,'(reported) grade at 1,500',R(5,1500))
