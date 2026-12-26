# #821 (measuring session): each arm's own growth per leg (read.js HEADS = different things by 2.5% of the living, and their grade; mean of
# three universes), and the power of time it follows: log(value) on log(t), t = legs since the founders (N5's 12 legs before N6 began).
import re,glob,math,os,sys
D=os.path.dirname(os.path.abspath(__file__)); rows={}
for f in sorted(glob.glob(D+'/asks-leg*.txt'),key=lambda x:int(re.search(r'leg(\d+)',x)[1])):
    L=int(re.search(r'leg(\d+)',f)[1]); v={'A':[],'B':[]}
    for l in open(f):
        m=re.match(r'([AB])-L\d+-\S+\s+creatures \d+ generation (\d+) \| held ([\d.]+) .*HEADS (\d+) grade (\d+)',l)
        if m: v[m[1]].append((float(m[3]),int(m[4]),int(m[5]),int(m[2])))
    rows[L]={a:[sum(x[i] for x in v[a])/len(v[a]) for i in range(4)] for a in 'AB' if v[a]}
def fit(pts):
    xs=[math.log(t) for t,_ in pts]; ys=[math.log(y) for _,y in pts]; n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
print('leg  A held things grade gen | B held things grade gen | B/A things grade')
for L,r in rows.items(): a,b=r['A'],r['B']; print('%3d  %6.1f %5.0f %6.0f %4.0f | %6.1f %5.0f %6.0f %4.0f | %.2f %.2f'%(L,*a,*b,b[1]/a[1],b[2]/a[2]))
for a in 'AB':
    for i,nm in ((1,'things'),(2,'grade'),(0,'held')):
        pts=[(12+L,rows[L][a][i]) for L in rows]
        if len(pts)>=3: print(a,nm,'~ t^%.2f over legs %d-%d'%(fit(pts),min(rows),max(rows)), ' last three legs t^%.2f'%fit(pts[-3:]))
