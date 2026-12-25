# #707 SECOND EXPERIMENT (lab/port/out-707/PREREG.md, registered 03:53 UTC 25 Dec), read at leg 20:
# B = lab/port/out-707/N (x-B.html, TASK_ASKMU .8; files labelled A), A = lab/port/out-704/H (x-A.html, the horizon run). Same leg-10 profile, same host, one after the other, four cores each.
import json,re,os
DA,DB='lab/port/out-704/H','lab/port/out-707/N'
def asks(D,L):
    out={}
    for l in open(f'{D}/asks-leg{L}.txt'):
        m=re.match(r'A-L\d+-(\S+)\s',l)
        if m: out[m.group(1)]=(float(re.search(r'asks held ([\d.]+)',l).group(1)),float(re.search(r'level sum ([\d.]+)',l).group(1)))
    return out
def share(D,L): return [float(x) for x in re.findall(r'share of gz ([\d.]+)%',open(f'{D}/size-leg{L}.txt').read())]
def runs(D,L):
    R=[json.loads(l) for l in open(f'{D}/A-leg{L}.jsonl') if l.startswith('{')]; r=[x for x in R if x.get('slots')][-1]
    return sum((q[12].get('runs') or 0) for q in r['slots'])
U=('collective','u0','u1'); A20,B20,B15=asks(DA,20),asks(DB,20),asks(DB,15); m=lambda d,i:sum(d[u][i] for u in U)/3
l1=m(B20,0)/m(A20,0); above=all(B20[u][0]>A20[u][0] for u in U); l2=m(B20,1)/m(A20,1); l3=m(B20,0)/m(B15,0)
sh=max(share(DB,20)); ct=sum(runs(DB,L) for L in range(11,21))/sum(runs(DA,L) for L in range(11,21))
for u in U: print(f'{u:11s} asks held A {A20[u][0]:.2f} B {B20[u][0]:.2f} | level sum A {A20[u][1]:.1f} B {B20[u][1]:.1f} | B leg 15 {B15[u][0]:.2f}')
print(f'1. things held B/A mean {l1:.3f} (>= 1.3) and above A in all three: {above} -> {"PASS" if l1>=1.3 and above else "FAIL"}')
print(f'2. level sum B/A {l2:.3f} (>= 1.15) -> {"PASS" if l2>=1.15 else "FAIL"}')
print(f'3. B leg 20 / its leg 15 {l3:.3f} (>= 1.1) -> {"PASS" if l3>=1.1 else "FAIL"}')
print(f'4. ask share at leg 20 max {sh:.2f}% (<= 10) and creature-ticks legs 11-20 B/A {ct:.3f} (>= 0.95) -> {"PASS" if sh<=10 and ct>=0.95 else "FAIL"}')
